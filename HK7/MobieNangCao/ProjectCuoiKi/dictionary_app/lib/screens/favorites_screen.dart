import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../services/firestore_service.dart';

class FavoritesScreen extends StatefulWidget {
  @override
  _FavoritesScreenState createState() => _FavoritesScreenState();
}

class _FavoritesScreenState extends State<FavoritesScreen> {
  final FirestoreService _firestoreService = FirestoreService();

  @override
  Widget build(BuildContext context) {
    final user = FirebaseAuth.instance.currentUser;

    if (user == null) {
      return Scaffold(
        appBar: AppBar(
          title: Row(
            children: [
              Icon(Icons.favorite, size: 24),
              SizedBox(width: 8),
              Text('Từ yêu thích'),
            ],
          ),
        ),
        body: Center(
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(Icons.lock, size: 64, color: Colors.grey),
              SizedBox(height: 16),
              Text(
                'Vui lòng đăng nhập để xem từ yêu thích',
                style: TextStyle(fontSize: 16),
              ),
              SizedBox(height: 24),
              ElevatedButton.icon(
                icon: Icon(Icons.login),
                label: Text('Đăng nhập'),
                onPressed: () {
                  // Navigate to login screen
                  Navigator.of(context).pushNamed('/login');
                },
              ),
            ],
          ),
        ),
      );
    }

    return Scaffold(
      appBar: AppBar(
        title: Row(
          children: [
            Icon(Icons.favorite, size: 24),
            SizedBox(width: 8),
            Text('Từ yêu thích'),
          ],
        ),
      ),
      body: _buildLocalFavorites(user),
    );
  }

  Widget _buildLocalFavorites(User user) {
    return FutureBuilder<List<Map<String, dynamic>>>(
      future: _firestoreService.getLocalFavorites(user.uid),
      builder: (context, snapshot) {
        if (snapshot.connectionState == ConnectionState.waiting) {
          return Center(child: CircularProgressIndicator());
        }

        if (snapshot.hasError) {
          print('Error loading favorites: ${snapshot.error}');
          return Center(
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.error_outline, size: 60, color: Colors.red),
                SizedBox(height: 16),
                Text('Không thể tải danh sách yêu thích'),
                SizedBox(height: 8),
                ElevatedButton(
                  child: Text('Thử lại'),
                  onPressed: () => setState(() {}),
                ),
              ],
            ),
          );
        }

        // Handle empty data
        final favorites = snapshot.data ?? [];
        if (favorites.isEmpty) {
          return _buildEmptyState();
        }

        return ListView.builder(
          padding: EdgeInsets.all(8),
          itemCount: favorites.length,
          itemBuilder: (context, index) {
            final data = favorites[index];
            final String id = data['id']?.toString() ?? '';
            final String word = data['word']?.toString() ?? 'Không có từ';
            final String meaning = data['meaning']?.toString() ?? '';
            final String timestamp = data['timestamp']?.toString() ?? '';

            return Dismissible(
              key: Key(id),
              background: Container(
                color: Colors.red,
                alignment: Alignment.centerRight,
                padding: EdgeInsets.symmetric(horizontal: 20),
                child: Icon(Icons.delete, color: Colors.white),
              ),
              direction: DismissDirection.endToStart,
              onDismissed: (direction) {
                _firestoreService.removeFavorite(id);
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(content: Text("Đã xóa khỏi danh sách yêu thích")),
                );
              },
              child: Card(
                elevation: 2,
                margin: EdgeInsets.symmetric(vertical: 4),
                child: ListTile(
                  leading: CircleAvatar(
                    child: Icon(Icons.favorite),
                    backgroundColor: Theme.of(context).primaryColorLight,
                  ),
                  title: Text(
                    word,
                    style: TextStyle(fontWeight: FontWeight.bold),
                  ),
                  subtitle: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(meaning),
                      Text(
                        timestamp,
                        style: TextStyle(fontSize: 12, color: Colors.grey),
                      ),
                    ],
                  ),
                  isThreeLine: true,
                  onTap: () {
                    // Chuyển đến tra từ này
                    Navigator.of(
                      context,
                    ).pushNamed('/word-detail', arguments: word);
                  },
                ),
              ),
            );
          },
        );
      },
    );
  }

  // Thêm phương thức hiển thị trạng thái rỗng
  Widget _buildEmptyState() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(Icons.favorite_border, size: 80, color: Colors.grey),
          SizedBox(height: 16),
          Text(
            'Chưa có từ yêu thích',
            style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
          ),
          SizedBox(height: 8),
          Text(
            'Các từ bạn yêu thích sẽ xuất hiện ở đây',
            style: TextStyle(color: Colors.grey[600]),
          ),
        ],
      ),
    );
  }

  String _formatTimestamp(Timestamp timestamp) {
    final DateTime dateTime = timestamp.toDate();
    return '${dateTime.day}/${dateTime.month}/${dateTime.year} ${dateTime.hour}:${dateTime.minute}';
  }
}
