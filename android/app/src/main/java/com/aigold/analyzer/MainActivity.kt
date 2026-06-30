package com.aigold.analyzer

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import com.aigold.analyzer.ui.LoginScreen
import com.aigold.analyzer.ui.DashboardScreen
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.material.MaterialTheme
import androidx.compose.material.Surface

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme {
                Surface {
                    val token = remember { mutableStateOf<String?>(null) }
                    if (token.value == null) {
                        LoginScreen(onLoginSuccess = { t -> token.value = t })
                    } else {
                        DashboardScreen(token = token.value!!)
                    }
                }
            }
        }
    }
}
