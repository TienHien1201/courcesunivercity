import 'package:audioplayers/audioplayers.dart';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../models/dictionary_entry.dart';
import '../services/dictionary_service.dart';
import '../services/firestore_service.dart';
import '../services/connectivity_service.dart';
import 'favorites_screen.dart';
import 'history_screen.dart';
import 'profile_screen.dart';

class DictionaryScreen extends StatefulWidget {
  const DictionaryScreen({super.key});

  @override
  State<DictionaryScreen> createState() => _DictionaryScreenState();
}

class _DictionaryScreenState extends State<DictionaryScreen> {
  final TextEditingController _searchController = TextEditingController();
  final AudioPlayer _audioPlayer = AudioPlayer();
  Future<List<DictionaryEntry>>? _dictionaryEntries;
  String _searchTerm = 'welcome';
  final DictionaryService _dictionaryService = DictionaryService();
  final FirestoreService _firestoreService = FirestoreService();
  final ConnectivityService _connectivityService = ConnectivityService();
  bool _isOnline = true;

  void _performSearch() {
    setState(() {
      if (_searchController.text.isNotEmpty) {
        _searchTerm = _searchController.text.trim();
        _dictionaryEntries = _dictionaryService.searchWord(_searchTerm).then((
          entries,
        ) {
          _saveHistory(_searchTerm);
          return entries;
        });
      }
    });
  }

  Future<void> _saveHistory(String word) async {
    final user = FirebaseAuth.instance.currentUser;
    if (user != null) {
      await _firestoreService.addHistory(user.uid, word);
    }
  }

  void _playAudio(String? audioUrl) async {
    if (audioUrl != null && audioUrl.isNotEmpty) {
      await _audioPlayer.play(UrlSource(audioUrl));
    }
  }

  void _checkConnectivity() async {
    bool isConnected = await _connectivityService.isConnected();
    if (isConnected != _isOnline) {
      setState(() {
        _isOnline = isConnected;
      });

      if (_isOnline) {
        // We're back online, sync data
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Kết nối trở lại. Đang đồng bộ dữ liệu...')),
        );
        await _firestoreService.syncLocalData();
        ScaffoldMessenger.of(
          context,
        ).showSnackBar(SnackBar(content: Text('Đồng bộ dữ liệu thành công')));
      } else {
        // We're offline
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text(
              'Đang ở chế độ ngoại tuyến. Dữ liệu sẽ được đồng bộ khi có kết nối.',
            ),
          ),
        );
      }
    }
  }

  @override
  void initState() {
    super.initState();
    _dictionaryEntries = _dictionaryService.searchWord(_searchTerm);

    // Check initial connectivity state
    _connectivityService.isConnected().then((connected) {
      setState(() {
        _isOnline = connected;
      });
    });

    // Listen for connectivity changes
    _connectivityService.connectivityStream.listen((result) {
      _checkConnectivity();
    });
  }

  @override
  void dispose() {
    _searchController.dispose();
    _audioPlayer.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('English Dictionary'),
        actions: [
          IconButton(
            icon: Icon(Icons.favorite),
            onPressed:
                () => Navigator.push(
                  context,
                  MaterialPageRoute(builder: (_) => FavoritesScreen()),
                ),
          ),
          IconButton(
            icon: Icon(Icons.history),
            onPressed:
                () => Navigator.push(
                  context,
                  MaterialPageRoute(builder: (_) => HistoryScreen()),
                ),
          ),
          IconButton(
            icon: Icon(Icons.person),
            onPressed:
                () => Navigator.push(
                  context,
                  MaterialPageRoute(builder: (_) => ProfileScreen()),
                ),
          ),
        ],
      ),
      body: Column(
        children: [
          Padding(
            padding: const EdgeInsets.all(16.0),
            child: Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _searchController,
                    decoration: InputDecoration(
                      hintText: 'Nhập từ cần tra',
                      border: OutlineInputBorder(),
                      contentPadding: EdgeInsets.symmetric(
                        horizontal: 16,
                        vertical: 8,
                      ),
                    ),
                    onSubmitted: (_) => _performSearch(),
                  ),
                ),
                SizedBox(width: 8),
                ElevatedButton(
                  onPressed: _performSearch,
                  child: Text('Tra cứu'),
                ),
              ],
            ),
          ),
          Expanded(
            child: FutureBuilder(
              future: _dictionaryEntries,
              builder: (context, snapshot) {
                if (snapshot.connectionState == ConnectionState.waiting) {
                  return Center(child: CircularProgressIndicator());
                } else if (snapshot.hasError) {
                  return Center(
                    child: Padding(
                      padding: const EdgeInsets.all(16.0),
                      child: Column(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          Icon(
                            Icons.error_outline,
                            size: 60,
                            color: Colors.red,
                          ),
                          SizedBox(height: 16),
                          Text(
                            'Lỗi: ${snapshot.error}',
                            style: TextStyle(fontSize: 18),
                            textAlign: TextAlign.center,
                          ),
                        ],
                      ),
                    ),
                  );
                } else if (!snapshot.hasData || snapshot.data!.isEmpty) {
                  return Center(child: Text('Không tìm thấy dữ liệu'));
                } else {
                  return DictionaryEntryView(entries: snapshot.data!);
                }
              },
            ),
          ),
        ],
      ),
    );
  }
}

class DictionaryEntryView extends StatelessWidget {
  final List<DictionaryEntry> entries;
  final AudioPlayer audioPlayer = AudioPlayer();
  final FirestoreService _firestoreService = FirestoreService();

  DictionaryEntryView({super.key, required this.entries});

  String? _getFirstAvailableAudio(List<Phonetic> phonetics) {
    for (var phonetic in phonetics) {
      if (phonetic.audio != null && phonetic.audio!.isNotEmpty) {
        return phonetic.audio;
      }
    }
    return null;
  }

  // lib/screens/dictionary_screen.dart
  Future<void> _saveFavorite(
    DictionaryEntry entry,
    BuildContext context,
  ) async {
    final user = FirebaseAuth.instance.currentUser;
    if (user != null) {
      try {
        await _firestoreService.addFavorite(
          user.uid,
          entry.word,
          entry.meanings[0].definitions[0].definition,
        );
        ScaffoldMessenger.of(
          context,
        ).showSnackBar(SnackBar(content: Text('Đã lưu vào yêu thích')));
      } catch (e) {
        ScaffoldMessenger.of(
          context,
        ).showSnackBar(SnackBar(content: Text('Lỗi: $e')));
      }
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Vui lòng đăng nhập để lưu từ yêu thích')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return ListView.builder(
      itemCount: entries.length,
      itemBuilder: (context, index) {
        final entry = entries[index];
        final String? audioUrl = _getFirstAvailableAudio(entry.phonetics);

        return Padding(
          padding: const EdgeInsets.all(16.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  Expanded(
                    child: Text(
                      entry.word,
                      style: TextStyle(
                        fontSize: 28,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ),
                  if (audioUrl != null)
                    IconButton(
                      icon: Icon(Icons.volume_up),
                      onPressed: () {
                        audioPlayer.play(UrlSource(audioUrl));
                      },
                    ),
                  IconButton(
                    icon: Icon(Icons.favorite_border),
                    onPressed:
                        () => _saveFavorite(entry, context), // Truyền context
                  ),
                ],
              ),
              if (entry.phonetic != null)
                Text(
                  entry.phonetic!,
                  style: TextStyle(fontSize: 18, fontStyle: FontStyle.italic),
                ),
              SizedBox(height: 20),
              ...entry.meanings
                  .map(
                    (meaning) => Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Container(
                          padding: EdgeInsets.symmetric(
                            horizontal: 8,
                            vertical: 4,
                          ),
                          decoration: BoxDecoration(
                            color: Colors.blue.withOpacity(0.1),
                            borderRadius: BorderRadius.circular(4),
                          ),
                          child: Text(
                            meaning.partOfSpeech,
                            style: TextStyle(
                              fontWeight: FontWeight.bold,
                              fontStyle: FontStyle.italic,
                            ),
                          ),
                        ),
                        SizedBox(height: 8),
                        ...meaning.definitions.asMap().entries.map((defEntry) {
                          final idx = defEntry.key;
                          final def = defEntry.value;
                          return Padding(
                            padding: const EdgeInsets.only(bottom: 12.0),
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Row(
                                  crossAxisAlignment: CrossAxisAlignment.start,
                                  children: [
                                    Text(
                                      '${idx + 1}. ',
                                      style: TextStyle(
                                        fontWeight: FontWeight.bold,
                                      ),
                                    ),
                                    Expanded(child: Text(def.definition)),
                                  ],
                                ),
                                if (def.example != null)
                                  Padding(
                                    padding: const EdgeInsets.only(
                                      left: 16.0,
                                      top: 4.0,
                                    ),
                                    child: Text(
                                      '• Ví dụ: "${def.example}"',
                                      style: TextStyle(
                                        fontStyle: FontStyle.italic,
                                        color: Colors.grey[700],
                                      ),
                                    ),
                                  ),
                                if (def.synonyms.isNotEmpty)
                                  Padding(
                                    padding: const EdgeInsets.only(
                                      left: 16.0,
                                      top: 4.0,
                                    ),
                                    child: Text(
                                      '• Từ đồng nghĩa: ${def.synonyms.join(", ")}',
                                      style: TextStyle(color: Colors.blue[700]),
                                    ),
                                  ),
                                if (def.antonyms.isNotEmpty)
                                  Padding(
                                    padding: const EdgeInsets.only(
                                      left: 16.0,
                                      top: 4.0,
                                    ),
                                    child: Text(
                                      '• Từ trái nghĩa: ${def.antonyms.join(", ")}',
                                      style: TextStyle(color: Colors.red[700]),
                                    ),
                                  ),
                              ],
                            ),
                          );
                        }).toList(),
                        Divider(thickness: 1),
                      ],
                    ),
                  )
                  .toList(),
            ],
          ),
        );
      },
    );
  }
}
