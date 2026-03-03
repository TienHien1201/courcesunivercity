// lib/services/dictionary_service.dart
import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/dictionary_entry.dart';
import 'database_helper.dart';
import 'connectivity_service.dart';

class DictionaryService {
  final String _apiUrl = 'https://api.dictionaryapi.dev/api/v2/entries/en/';
  final DatabaseHelper _dbHelper = DatabaseHelper.instance;
  final ConnectivityService _connectivityService = ConnectivityService();

  Future<List<DictionaryEntry>> searchWord(String word) async {
    // First check if we're online
    bool isOnline = await _connectivityService.isConnected();

    if (isOnline) {
      try {
        // Try online API first
        final response = await http.get(Uri.parse('$_apiUrl$word'));

        if (response.statusCode == 200) {
          final List<dynamic> data = json.decode(response.body);
          List<DictionaryEntry> entries =
              data.map((item) => DictionaryEntry.fromJson(item)).toList();

          // Save entries to local database for offline access
          for (var entry in entries) {
            await _dbHelper.insertDictionaryEntry(entry);
          }

          return entries;
        } else {
          // API error, try local database
          return await _dbHelper.getDictionaryEntries(word);
        }
      } catch (e) {
        // Network error, try local database
        return await _dbHelper.getDictionaryEntries(word);
      }
    } else {
      // Offline mode, fetch from database
      return await _dbHelper.getDictionaryEntries(word);
    }
  }
}
