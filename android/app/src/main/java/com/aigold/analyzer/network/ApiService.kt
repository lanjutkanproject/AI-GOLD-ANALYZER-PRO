package com.aigold.analyzer.network

import okhttp3.MediaType.Companion.toMediaTypeOrNull
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import com.google.gson.Gson

object ApiService {
    private val client = OkHttpClient()
    private val gson = Gson()
    private val BASE = "http://10.0.2.2:8000" // emulator localhost

    fun login(username: String, password: String) : String {
        val json = gson.toJson(mapOf("username" to username, "password" to password))
        val req = Request.Builder()
            .url("$BASE/auth/login")
            .post(json.toRequestBody("application/json".toMediaTypeOrNull()))
            .build()
        client.newCall(req).execute().use { resp ->
            if (!resp.isSuccessful) throw Exception("Login failed: ${resp.code}")
            val body = resp.body?.string() ?: throw Exception("Empty body")
            val map = gson.fromJson(body, Map::class.java)
            return map["access_token"] as String
        }
    }

    fun getDashboard() : Map<*, *> {
        val req = Request.Builder()
            .url("$BASE/dashboard")
            .get()
            .build()
        client.newCall(req).execute().use { resp ->
            val body = resp.body?.string() ?: "{}"
            return gson.fromJson(body, Map::class.java)
        }
    }
}
