import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:flutter/material.dart';
import 'package:connectivity_plus/connectivity_plus.dart';
import 'firebase_options.dart';
import 'screens/login_screen.dart';
import 'screens/register_screen.dart'; // Add this import
import 'screens/dictionary_screen.dart';
import 'services/firestore_service.dart';
import 'services/connectivity_service.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();

  try {
    await Firebase.initializeApp(
      options: DefaultFirebaseOptions.currentPlatform,
    );
    print('Firebase initialized successfully');

    // Configure Firestore for better offline support
    FirebaseFirestore.instance.settings = const Settings(
      persistenceEnabled: true,
      cacheSizeBytes: Settings.CACHE_SIZE_UNLIMITED,
      sslEnabled: true,
    );
  } catch (e) {
    print('Error initializing Firebase: $e');
    // Hiển thị màn hình lỗi nếu khởi tạo thất bại
    runApp(
      MaterialApp(
        home: Scaffold(
          body: Center(
            child: Text(
              'Không thể khởi tạo Firebase: $e\nVui lòng kiểm tra kết nối và thử lại.',
              textAlign: TextAlign.center,
              style: TextStyle(color: Colors.red, fontSize: 16),
            ),
          ),
        ),
      ),
    );
    return; // Dừng ứng dụng nếu khởi tạo thất bại
  }

  runApp(const MyApp());
}

class MyApp extends StatefulWidget {
  const MyApp({super.key});

  @override
  _MyAppState createState() => _MyAppState();
}

class _MyAppState extends State<MyApp> {
  final ConnectivityService _connectivityService = ConnectivityService();
  final FirestoreService _firestoreService = FirestoreService();
  bool _isOnline = true;

  @override
  void initState() {
    super.initState();

    // Check initial connectivity and sync data if online
    _connectivityService.isConnected().then((connected) {
      setState(() {
        _isOnline = connected;
      });

      if (_isOnline) {
        _syncData();
      }
    });

    // Listen for connectivity changes
    _connectivityService.connectivityStream.listen((result) {
      bool newConnected = result != ConnectivityResult.none;
      if (!_isOnline && newConnected) {
        // We're back online, sync data
        setState(() {
          _isOnline = true;
        });
        _syncData();
      } else if (_isOnline && !newConnected) {
        // We're offline
        setState(() {
          _isOnline = false;
        });
      }
    });
  }

  Future<void> _syncData() async {
    try {
      await _firestoreService.syncLocalData();
      print('Data synced successfully');
    } catch (e) {
      print('Error syncing data: $e');
    }
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'English Dictionary',
      theme: ThemeData(
        primarySwatch: Colors.blue,
        appBarTheme: AppBarTheme(
          backgroundColor: _isOnline ? Colors.blue : Colors.grey,
        ),
      ),
      // Add routes to easily navigate between screens
      routes: {
        '/login': (context) => LoginScreen(),
        '/register': (context) => RegisterScreen(),
        '/dictionary': (context) => const DictionaryScreen(),
      },
      home: StreamBuilder<User?>(
        stream: FirebaseAuth.instance.authStateChanges(),
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(child: CircularProgressIndicator());
          }
          if (snapshot.hasData) {
            return const DictionaryScreen();
          }
          return LoginScreen();
        },
      ),
    );
  }
}
