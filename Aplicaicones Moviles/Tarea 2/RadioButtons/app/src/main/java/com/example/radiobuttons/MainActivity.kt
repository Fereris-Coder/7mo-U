package com.example.radiobuttons

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.appcompat.app.AppCompatDelegate
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

// Menú principal: abre cada ejercicio de RadioButtons mediante un Intent
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        // Antes de dibujar la pantalla, aplicamos el tema guardado (ejercicio 2)
        val prefs = getSharedPreferences("config", MODE_PRIVATE)
        AppCompatDelegate.setDefaultNightMode(
            prefs.getInt("modo_tema", AppCompatDelegate.MODE_NIGHT_FOLLOW_SYSTEM)
        )

        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_main)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }

        val btnencuesta = findViewById<Button>(R.id.btn_encuesta)
        val btntema = findViewById<Button>(R.id.btn_tema)
        val btnquiz = findViewById<Button>(R.id.btn_quiz)
        val btnpropina = findViewById<Button>(R.id.btn_propina)
        val btnconversor = findViewById<Button>(R.id.btn_conversor)

        btnencuesta.setOnClickListener {
            startActivity(Intent(this, EncuestaActivity::class.java))
        }
        btntema.setOnClickListener {
            startActivity(Intent(this, TemaActivity::class.java))
        }
        btnquiz.setOnClickListener {
            startActivity(Intent(this, QuizActivity::class.java))
        }
        btnpropina.setOnClickListener {
            startActivity(Intent(this, PropinaActivity::class.java))
        }
        btnconversor.setOnClickListener {
            startActivity(Intent(this, ConversorActivity::class.java))
        }
    }
}
