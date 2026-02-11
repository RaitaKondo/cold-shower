import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:flutter_secure_storage/flutter_secure_storage.dart';

class Api {
  static const baseUrl = "http://localhost:8000";
  static const storage = FlutterSecureStorage();

  static Future<void> saveToken(String token) => storage.write(key: "token", value: token);
  static Future<String?> loadToken() => storage.read(key: "token");
  static Future<void> logout() => storage.delete(key: "token");

  static Future<void> register(String email, String password) async {
    final res = await http.post(
      Uri.parse("$baseUrl/users/register"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({"email": email, "password": password}),
    );
    if (res.statusCode >= 400) throw Exception(res.body);
  }

  static Future<void> login(String email, String password) async {
    final res = await http.post(
      Uri.parse("$baseUrl/auth/login"),
      headers: {"Content-Type": "application/x-www-form-urlencoded"},
      body: {"username": email, "password": password},
    );
    if (res.statusCode >= 400) throw Exception(res.body);
    final data = jsonDecode(res.body);
    await saveToken(data["access_token"]);
  }

  static Future<void> createRecord(int value, String? memo) async {
    final token = await loadToken();
    final res = await http.post(
      Uri.parse("$baseUrl/records"),
      headers: {
        "Content-Type": "application/json",
        "Authorization": "Bearer $token",
      },
      body: jsonEncode({"value": value, "memo": memo}),
    );
    if (res.statusCode >= 400) throw Exception(res.body);
  }

  static Future<List<dynamic>> listRecords() async {
    final token = await loadToken();
    final res = await http.get(
      Uri.parse("$baseUrl/records"),
      headers: {"Authorization": "Bearer $token"},
    );
    if (res.statusCode >= 400) throw Exception(res.body);
    return jsonDecode(res.body);
  }
}
