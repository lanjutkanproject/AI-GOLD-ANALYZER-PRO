package com.aigold.analyzer.ui

import androidx.compose.foundation.layout.*
import androidx.compose.material.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.aigold.analyzer.network.ApiService
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch

@Composable
fun DashboardScreen(token: String) {
    var data by remember { mutableStateOf("Loading...") }
    Column(modifier = Modifier.fillMaxSize().padding(16.dp)) {
        Text(text = "Dashboard", style = MaterialTheme.typography.h5)
        Spacer(modifier = Modifier.height(8.dp))
        Button(onClick = {
            CoroutineScope(Dispatchers.IO).launch {
                try {
                    val resp = ApiService.getDashboard()
                    data = resp.toString()
                } catch (e: Exception) {
                    data = "Error: " + e.message
                }
            }
        }) {
            Text("Refresh")
        }
        Spacer(modifier = Modifier.height(12.dp))
        Text(text = data)
    }
}
