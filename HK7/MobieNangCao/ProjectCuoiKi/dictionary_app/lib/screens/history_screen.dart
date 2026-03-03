import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:intl/intl.dart';
import '../services/firestore_service.dart';

class HistoryScreen extends StatefulWidget {
  @override
  _HistoryScreenState createState() => _HistoryScreenState();
}

class _HistoryScreenState extends State<HistoryScreen> {
  final FirestoreService _firestoreService = FirestoreService();

  @override
  Widget build(BuildContext context) {
    final user = FirebaseAuth.instance.currentUser;

    if (user == null) {
      return Scaffold(
        appBar: AppBar(
          title: Row(
            children: [
              Icon(Icons.history, size: 24),
              SizedBox(width: 8),
              Text('Lịch sử tra cứu'),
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
                'Vui lòng đăng nhập để xem lịch sử',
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
            Icon(Icons.history, size: 24),
            SizedBox(width: 8),
            Text('Lịch sử tra cứu'),
          ],
        ),
        actions: [
          IconButton(
            icon: Icon(Icons.delete_sweep),
            tooltip: 'Xóa tất cả lịch sử',
            onPressed: () {
              _showClearHistoryDialog(context, user.uid);
            },
          ),
        ],
      ),
      body: _buildLocalHistory(user),
    );
  }

  Widget _buildLocalHistory(User user) {
    return FutureBuilder<List<Map<String, dynamic>>>(
      future: _firestoreService.getLocalHistory(user.uid),
      builder: (context, snapshot) {
        if (snapshot.connectionState == ConnectionState.waiting) {
          return Center(child: CircularProgressIndicator());
        }
        if (!snapshot.hasData || snapshot.data!.isEmpty) {
          return _buildEmptyState();
        }

        return ListView.builder(
          padding: EdgeInsets.all(8),
          itemCount: snapshot.data!.length,
          itemBuilder: (context, index) {
            final data = snapshot.data![index];

            return Dismissible(
              key: Key(data['id']),
              background: Container(
                color: Colors.red,
                alignment: Alignment.centerRight,
                padding: EdgeInsets.symmetric(horizontal: 20),
                child: Icon(Icons.delete, color: Colors.white),
              ),
              direction: DismissDirection.endToStart,
              onDismissed: (direction) {
                _firestoreService.removeHistoryItem(data['id']);
                ScaffoldMessenger.of(
                  context,
                ).showSnackBar(SnackBar(content: Text("Đã xóa khỏi lịch sử")));
              },
              child: Card(
                elevation: 2,
                margin: EdgeInsets.symmetric(vertical: 4),
                child: ListTile(
                  leading: CircleAvatar(
                    child: Text(data['word'][0].toUpperCase()),
                    backgroundColor: Theme.of(context).primaryColorLight,
                  ),
                  title: Text(
                    data['word'],
                    style: TextStyle(fontWeight: FontWeight.bold),
                  ),
                  subtitle: Text(data['timestamp'] ?? ''),
                  trailing: Icon(Icons.arrow_forward_ios, size: 16),
                  onTap: () {
                    // Pass word back to previous screen
                    Navigator.pop(context, data['word']);
                  },
                ),
              ),
            );
          },
        );
      },
    );
  }

  Widget _buildEmptyState() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(Icons.history_toggle_off, size: 80, color: Colors.grey),
          SizedBox(height: 16),
          Text(
            'Chưa có lịch sử tra cứu',
            style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
          ),
          SizedBox(height: 8),
          Text(
            'Các từ bạn tra cứu sẽ xuất hiện ở đây',
            style: TextStyle(color: Colors.grey[600]),
          ),
        ],
      ),
    );
  }

  String _formatTimestamp(Timestamp timestamp) {
    final DateTime dateTime = timestamp.toDate();
    final DateFormat formatter = DateFormat('dd/MM/yyyy HH:mm');
    return formatter.format(dateTime);
  }

  void _showClearHistoryDialog(BuildContext context, String userId) {
    showDialog(
      context: context,
      builder:
          (context) => AlertDialog(
            title: Text('Xóa lịch sử'),
            content: Text('Bạn có chắc muốn xóa tất cả lịch sử tra cứu?'),
            actions: [
              TextButton(
                child: Text('Hủy'),
                onPressed: () => Navigator.of(context).pop(),
              ),
              TextButton(
                child: Text('Xóa'),
                onPressed: () {
                  _firestoreService.clearHistory(userId);
                  Navigator.of(context).pop();
                  ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(content: Text('Đã xóa toàn bộ lịch sử')),
                  );
                },
              ),
            ],
          ),
    );
  }
}
