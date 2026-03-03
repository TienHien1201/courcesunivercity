import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:intl/intl.dart';
import 'connectivity_service.dart';
import 'database_helper.dart';

class FirestoreService {
  final FirebaseFirestore _firestore = FirebaseFirestore.instance;
  final DatabaseHelper _dbHelper = DatabaseHelper.instance;
  final ConnectivityService _connectivityService = ConnectivityService();

  // Add to favorites
  Future<void> addFavorite(String userId, String word, String meaning) async {
    bool isOnline = await _connectivityService.isConnected();

    // Always save to local database
    await _dbHelper.insertFavorite(userId, word, meaning);

    if (isOnline) {
      try {
        // If online, also save to Firestore
        final timestamp = DateFormat(
          'yyyy-MM-dd HH:mm:ss',
        ).format(DateTime.now());
        await _firestore.collection('favorites').add({
          'userId': userId,
          'word': word,
          'meaning': meaning,
          'timestamp': timestamp,
        });
      } catch (e) {
        print('Error adding favorite to Firestore: $e');
        // Data is already saved locally, will sync later
      }
    }
  }

  // Get favorites
  Stream<QuerySnapshot> getFavorites(String userId) {
    return _firestore
        .collection('favorites')
        .where('userId', isEqualTo: userId)
        .orderBy('timestamp', descending: true)
        .snapshots();
  }

  // Get local favorites when offline
  Future<List<Map<String, dynamic>>> getLocalFavorites(String userId) async {
    try {
      return await _dbHelper.getFavorites(userId);
    } catch (e) {
      print('Error getting local favorites: $e');
      return []; // Return empty list instead of propagating the exception
    }
  }

  // Remove favorite
  Future<void> removeFavorite(String docId) async {
    bool isOnline = await _connectivityService.isConnected();

    // Always remove from local database
    await _dbHelper.removeFavorite(docId);

    if (isOnline) {
      try {
        // If online, also remove from Firestore
        await _firestore.collection('favorites').doc(docId).delete();
      } catch (e) {
        print('Error removing favorite from Firestore: $e');
      }
    }
  }

  // Check if word is favorite
  Future<bool> isFavorite(String userId, String word) async {
    bool isOnline = await _connectivityService.isConnected();

    if (isOnline) {
      try {
        final snapshot =
            await _firestore
                .collection('favorites')
                .where('userId', isEqualTo: userId)
                .where('word', isEqualTo: word)
                .get();
        return snapshot.docs.isNotEmpty;
      } catch (e) {
        // If online check fails, fall back to local
        return await _dbHelper.isFavorite(userId, word);
      }
    } else {
      // If offline, check local database
      return await _dbHelper.isFavorite(userId, word);
    }
  }

  // Add to history
  Future<void> addHistory(String userId, String word) async {
    bool isOnline = await _connectivityService.isConnected();

    // Always save to local database
    await _dbHelper.insertHistory(userId, word);

    if (isOnline) {
      try {
        // If online, also save to Firestore
        final timestamp = DateFormat(
          'yyyy-MM-dd HH:mm:ss',
        ).format(DateTime.now());
        await _firestore.collection('history').add({
          'userId': userId,
          'word': word,
          'timestamp': timestamp,
        });
      } catch (e) {
        print('Error adding history to Firestore: $e');
      }
    }
  }

  // Get history
  Stream<QuerySnapshot> getHistory(String userId) {
    return _firestore
        .collection('history')
        .where('userId', isEqualTo: userId)
        .orderBy('timestamp', descending: true)
        .snapshots();
  }

  // Get local history when offline
  Future<List<Map<String, dynamic>>> getLocalHistory(String userId) async {
    return await _dbHelper.getHistory(userId);
  }

  // Remove history item
  Future<void> removeHistoryItem(String docId) async {
    bool isOnline = await _connectivityService.isConnected();

    // Always remove from local database
    await _dbHelper.removeHistoryItem(docId);

    if (isOnline) {
      try {
        // If online, also remove from Firestore
        await _firestore.collection('history').doc(docId).delete();
      } catch (e) {
        print('Error removing history item from Firestore: $e');
      }
    }
  }

  // Clear all history for a user
  Future<void> clearHistory(String userId) async {
    bool isOnline = await _connectivityService.isConnected();

    // Always clear from local database
    await _dbHelper.clearHistory(userId);

    if (isOnline) {
      try {
        // If online, also clear from Firestore
        // Get all history items for this user
        final QuerySnapshot snapshot =
            await _firestore
                .collection('history')
                .where('userId', isEqualTo: userId)
                .get();

        // Create a batch operation to efficiently delete multiple documents
        final WriteBatch batch = _firestore.batch();

        // Add each document to the batch deletion
        for (final doc in snapshot.docs) {
          batch.delete(doc.reference);
        }

        // Execute the batch
        await batch.commit();
      } catch (e) {
        print('Error clearing history from Firestore: $e');
      }
    }
  }

  // Sync local data with Firestore
  Future<void> syncLocalData() async {
    bool isOnline = await _connectivityService.isConnected();

    if (!isOnline) {
      return; // Can't sync if offline
    }

    // Sync favorites
    final unsyncedFavorites = await _dbHelper.getUnsyncedFavorites();
    for (final favorite in unsyncedFavorites) {
      try {
        await _firestore.collection('favorites').add({
          'userId': favorite['userId'],
          'word': favorite['word'],
          'meaning': favorite['meaning'],
          'timestamp': favorite['timestamp'],
        });
        await _dbHelper.markFavoriteAsSynced(favorite['id']);
      } catch (e) {
        print('Error syncing favorite: $e');
      }
    }

    // Sync history
    final unsyncedHistory = await _dbHelper.getUnsyncedHistory();
    for (final history in unsyncedHistory) {
      try {
        await _firestore.collection('history').add({
          'userId': history['userId'],
          'word': history['word'],
          'timestamp': history['timestamp'],
        });
        await _dbHelper.markHistoryAsSynced(history['id']);
      } catch (e) {
        print('Error syncing history: $e');
      }
    }
  }
}
