import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:audioplayers/audioplayers.dart';

class DictionaryEntry {
  final String word;
  final String? phonetic;
  final List<Phonetic> phonetics;
  final List<Meaning> meanings;

  DictionaryEntry({
    required this.word,
    this.phonetic,
    required this.phonetics,
    required this.meanings,
  });

  factory DictionaryEntry.fromJson(Map<String, dynamic> json) {
    return DictionaryEntry(
      word: json['word'],
      phonetic: json['phonetic'],
      phonetics:
          (json['phonetics'] as List).map((p) => Phonetic.fromJson(p)).toList(),
      meanings:
          (json['meanings'] as List).map((m) => Meaning.fromJson(m)).toList(),
    );
  }
}

class Phonetic {
  final String? text;
  final String? audio;
  final String? sourceUrl;

  Phonetic({
    this.text,
    this.audio,
    this.sourceUrl,
  });

  factory Phonetic.fromJson(Map<String, dynamic> json) {
    return Phonetic(
      text: json['text'],
      audio: json['audio'],
      sourceUrl: json['sourceUrl'],
    );
  }
}

class Meaning {
  final String partOfSpeech;
  final List<Definition> definitions;

  Meaning({
    required this.partOfSpeech,
    required this.definitions,
  });

  factory Meaning.fromJson(Map<String, dynamic> json) {
    return Meaning(
      partOfSpeech: json['partOfSpeech'],
      definitions: (json['definitions'] as List)
          .map((d) => Definition.fromJson(d))
          .toList(),
    );
  }
}

class Definition {
  final String definition;
  final List<String> synonyms;
  final List<String> antonyms;
  final String? example;

  Definition({
    required this.definition,
    required this.synonyms,
    required this.antonyms,
    this.example,
  });

  factory Definition.fromJson(Map<String, dynamic> json) {
    return Definition(
      definition: json['definition'],
      synonyms:
          json['synonyms'] != null ? List<String>.from(json['synonyms']) : [],
      antonyms:
          json['antonyms'] != null ? List<String>.from(json['antonyms']) : [],
      example: json['example'],
    );
  }
}

class DictionaryScreen extends StatefulWidget {
  const DictionaryScreen({super.key});

  @override
  State<DictionaryScreen> createState() => _DictionaryScreenState();
}

class _DictionaryScreenState extends State<DictionaryScreen> {
  final TextEditingController _searchController = TextEditingController();
  final AudioPlayer _audioPlayer = AudioPlayer();
  Future<List<DictionaryEntry>>? _dictionaryEntries;
  String _searchTerm = 'welcome'; // Default search term

  Future<List<DictionaryEntry>> searchWord(String word) async {
    final url = 'https://api.dictionaryapi.dev/api/v2/entries/en/$word';
    final res = await http.get(Uri.parse(url));

    if (res.statusCode == 200) {
      List<dynamic> data = jsonDecode(res.body);
      return data.map((entry) => DictionaryEntry.fromJson(entry)).toList();
    } else if (res.statusCode == 404) {
      throw Exception('Word not found');
    } else {
      throw Exception('Failed to connect to server');
    }
  }

  void _performSearch() {
    setState(() {
      if (_searchController.text.isNotEmpty) {
        _searchTerm = _searchController.text.trim();
        _dictionaryEntries = searchWord(_searchTerm);
      }
    });
  }

  void _playAudio(String? audioUrl) async {
    if (audioUrl != null && audioUrl.isNotEmpty) {
      await _audioPlayer.play(UrlSource(audioUrl));
    }
  }

  @override
  void initState() {
    super.initState();
    _dictionaryEntries = searchWord(_searchTerm);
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
        backgroundColor: Colors.blue,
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
                      hintText: 'Enter a word',
                      border: OutlineInputBorder(),
                      contentPadding:
                          EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                    ),
                    onSubmitted: (_) => _performSearch(),
                  ),
                ),
                SizedBox(width: 8),
                ElevatedButton(
                  onPressed: _performSearch,
                  child: Text('Search'),
                ),
              ],
            ),
          ),
          Expanded(
            child: FutureBuilder(
              future: _dictionaryEntries,
              builder: (context, snapshot) {
                if (snapshot.connectionState == ConnectionState.waiting) {
                  return Center(
                    child: CircularProgressIndicator(),
                  );
                } else if (snapshot.hasError) {
                  return Center(
                    child: Padding(
                      padding: const EdgeInsets.all(16.0),
                      child: Column(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          Icon(Icons.error_outline,
                              size: 60, color: Colors.red),
                          SizedBox(height: 16),
                          Text(
                            'Error: ${snapshot.error}',
                            style: TextStyle(fontSize: 18),
                            textAlign: TextAlign.center,
                          ),
                        ],
                      ),
                    ),
                  );
                } else if (!snapshot.hasData || snapshot.data!.isEmpty) {
                  return Center(
                    child: Text('No data found'),
                  );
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

  DictionaryEntryView({super.key, required this.entries});

  String? _getFirstAvailableAudio(List<Phonetic> phonetics) {
    for (var phonetic in phonetics) {
      if (phonetic.audio != null && phonetic.audio!.isNotEmpty) {
        return phonetic.audio;
      }
    }
    return null;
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
                ],
              ),
              if (entry.phonetic != null)
                Text(
                  entry.phonetic!,
                  style: TextStyle(
                    fontSize: 18,
                    fontStyle: FontStyle.italic,
                  ),
                ),
              SizedBox(height: 20),
              ...entry.meanings
                  .map((meaning) => Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Container(
                            padding: EdgeInsets.symmetric(
                                horizontal: 8, vertical: 4),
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
                          ...meaning.definitions
                              .asMap()
                              .entries
                              .map((defEntry) {
                            final idx = defEntry.key;
                            final def = defEntry.value;
                            return Padding(
                              padding: const EdgeInsets.only(bottom: 12.0),
                              child: Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  Row(
                                    crossAxisAlignment:
                                        CrossAxisAlignment.start,
                                    children: [
                                      Text('${idx + 1}. ',
                                          style: TextStyle(
                                              fontWeight: FontWeight.bold)),
                                      Expanded(
                                        child: Text(def.definition),
                                      ),
                                    ],
                                  ),
                                  if (def.example != null)
                                    Padding(
                                      padding: const EdgeInsets.only(
                                          left: 16.0, top: 4.0),
                                      child: Text(
                                        '• Example: "${def.example}"',
                                        style: TextStyle(
                                          fontStyle: FontStyle.italic,
                                          color: Colors.grey[700],
                                        ),
                                      ),
                                    ),
                                  if (def.synonyms.isNotEmpty)
                                    Padding(
                                      padding: const EdgeInsets.only(
                                          left: 16.0, top: 4.0),
                                      child: Text(
                                        '• Synonyms: ${def.synonyms.join(", ")}',
                                        style:
                                            TextStyle(color: Colors.blue[700]),
                                      ),
                                    ),
                                  if (def.antonyms.isNotEmpty)
                                    Padding(
                                      padding: const EdgeInsets.only(
                                          left: 16.0, top: 4.0),
                                      child: Text(
                                        '• Antonyms: ${def.antonyms.join(", ")}',
                                        style:
                                            TextStyle(color: Colors.red[700]),
                                      ),
                                    ),
                                ],
                              ),
                            );
                          }).toList(),
                          Divider(thickness: 1),
                        ],
                      ))
                  .toList(),
            ],
          ),
        );
      },
    );
  }
}
