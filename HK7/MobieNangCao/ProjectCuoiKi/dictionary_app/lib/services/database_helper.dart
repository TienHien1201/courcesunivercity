import 'dart:async';
import 'package:path/path.dart';
import 'package:sqflite/sqflite.dart';
import 'package:intl/intl.dart';
import '../models/dictionary_entry.dart';

class DatabaseHelper {
  static final DatabaseHelper instance = DatabaseHelper._init();
  static Database? _database;

  DatabaseHelper._init();

  Future<Database> get database async {
    if (_database != null) return _database!;
    _database = await _initDB('dictionary.db');
    return _database!;
  }

  Future<Database> _initDB(String filePath) async {
    final dbPath = await getDatabasesPath();
    final path = join(dbPath, filePath);

    return await openDatabase(path, version: 1, onCreate: _createDB);
  }

  Future _createDB(Database db, int version) async {
    // Create dictionary entries table
    await db.execute('''
      CREATE TABLE dictionary_entries(
        id TEXT PRIMARY KEY,
        word TEXT NOT NULL,
        phonetic TEXT,
        meaning TEXT,
        example TEXT,
        audio_url TEXT
      )
    ''');

    // Create favorites table
    await db.execute('''
      CREATE TABLE favorites(
        id TEXT PRIMARY KEY,
        userId TEXT NOT NULL,
        word TEXT NOT NULL,
        meaning TEXT,
        timestamp TEXT,
        synced INTEGER DEFAULT 0
      )
    ''');

    // Create history table
    await db.execute('''
      CREATE TABLE history(
        id TEXT PRIMARY KEY,
        userId TEXT NOT NULL,
        word TEXT NOT NULL,
        timestamp TEXT,
        synced INTEGER DEFAULT 0
      )
    ''');
  }

  // Dictionary Entries operations
  Future<int> insertDictionaryEntry(DictionaryEntry entry) async {
    final db = await database;
    return await db.insert('dictionary_entries', {
      'id': entry.id ?? DateTime.now().millisecondsSinceEpoch.toString(),
      'word': entry.word,
      'phonetic': entry.phonetic ?? '',
      'meaning': entry.meaning ?? '',
      'example': entry.example ?? '',
      'audio_url': entry.audioUrl ?? '',
    });
  }

  Future<List<DictionaryEntry>> getDictionaryEntries(String word) async {
    final db = await database;
    final maps = await db.query(
      'dictionary_entries',
      where: 'word LIKE ?',
      whereArgs: ['%$word%'],
    );

    return maps.map((map) => DictionaryEntry.fromMap(map)).toList();
  }

  // Favorites operations
  Future<int> insertFavorite(String userId, String word, String meaning) async {
    final db = await database;
    final id = DateTime.now().millisecondsSinceEpoch.toString();
    final timestamp = DateFormat('yyyy-MM-dd HH:mm:ss').format(DateTime.now());

    return await db.insert('favorites', {
      'id': id,
      'userId': userId,
      'word': word,
      'meaning': meaning,
      'timestamp': timestamp,
      'synced': 0,
    });
  }

  Future<List<Map<String, dynamic>>> getFavorites(String userId) async {
    try {
      final db = await database;
      final result = await db.query(
        'favorites',
        where: 'userId = ?',
        whereArgs: [userId],
        orderBy: 'timestamp DESC',
      );
      print('Local favorites for user $userId: $result');
      return result;
    } catch (e) {
      print('Error retrieving local favorites: $e');
      // Return empty list instead of throwing exception
      return [];
    }
  }

  Future<int> removeFavorite(String id) async {
    final db = await database;
    return await db.delete('favorites', where: 'id = ?', whereArgs: [id]);
  }

  Future<bool> isFavorite(String userId, String word) async {
    final db = await database;
    final result = await db.query(
      'favorites',
      where: 'userId = ? AND word = ?',
      whereArgs: [userId, word],
    );
    return result.isNotEmpty;
  }

  Future<List<Map<String, dynamic>>> getUnsyncedFavorites() async {
    final db = await database;
    return await db.query('favorites', where: 'synced = ?', whereArgs: [0]);
  }

  Future<void> markFavoriteAsSynced(String id) async {
    final db = await database;
    await db.update(
      'favorites',
      {'synced': 1},
      where: 'id = ?',
      whereArgs: [id],
    );
  }

  // History operations
  Future<int> insertHistory(String userId, String word) async {
    final db = await database;
    final id = DateTime.now().millisecondsSinceEpoch.toString();
    final timestamp = DateFormat('yyyy-MM-dd HH:mm:ss').format(DateTime.now());

    return await db.insert('history', {
      'id': id,
      'userId': userId,
      'word': word,
      'timestamp': timestamp,
      'synced': 0,
    });
  }

  Future<List<Map<String, dynamic>>> getHistory(String userId) async {
    final db = await database;
    return await db.query(
      'history',
      where: 'userId = ?',
      whereArgs: [userId],
      orderBy: 'timestamp DESC',
    );
  }

  Future<List<Map<String, dynamic>>> getUnsyncedHistory() async {
    final db = await database;
    return await db.query('history', where: 'synced = ?', whereArgs: [0]);
  }

  Future<void> markHistoryAsSynced(String id) async {
    final db = await database;
    await db.update('history', {'synced': 1}, where: 'id = ?', whereArgs: [id]);
  }

  // Remove a specific history item
  Future<int> removeHistoryItem(String id) async {
    final db = await database;
    return await db.delete('history', where: 'id = ?', whereArgs: [id]);
  }

  // Clear all history for a user
  Future<int> clearHistory(String userId) async {
    final db = await database;
    return await db.delete('history', where: 'userId = ?', whereArgs: [userId]);
  }

  Future close() async {
    final db = await instance.database;
    db.close();
  }
}
