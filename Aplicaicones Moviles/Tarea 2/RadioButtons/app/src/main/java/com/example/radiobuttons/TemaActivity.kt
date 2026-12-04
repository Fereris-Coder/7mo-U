package com.example.radiobuttons

import android.os.Bundle
import android.widget.Button
import android.widget.RadioGroup
import android.widget.TextView
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.appcompat.app.AppCompatDelegate
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

// Ejercicio 2: Selector de Tema (Claro, Oscuro, Sistema) con RadioButtons
class TemaActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_tema)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }

        val rgtema = findViewById<RadioGroup>(R.id.rg_tema)
        val btnaplicar = findViewById<Button>(R.id.btn_aplicar)
        val lbltema = findViewById<TextView>(R.id.lbl_tema)
        val btnvolver = findViewById<Button>(R.id.btn_volver)

        // SharedPreferences: guarda el tema para que se mantenga al cerrar la app
        val prefs = getSharedPreferences("config", MODE_PRIVATE)
        val modoactual = prefs.getInt("modo_tema", AppCompatDelegate.MODE_NIGHT_FOLLOW_SYSTEM)

        // Marcamos el RadioButton que corresponde al tema guardado
        when (modoactual) {
            AppCompatDelegate.MODE_NIGHT_NO -> rgtema.check(R.id.rb_claro)
            AppCompatDelegate.MODE_NIGHT_YES -> rgtema.check(R.id.rb_oscuro)
            else -> rgtema.check(R.id.rb_sistema)
        }
        lbltema.text = "Tema actual: " + nombreTema(modoactual)

        btnaplicar.setOnClickListener {
            val modo = when (rgtema.checkedRadioButtonId) {
                R.id.rb_claro -> AppCompatDelegate.MODE_NIGHT_NO
                R.id.rb_oscuro -> AppCompatDelegate.MODE_NIGHT_YES
                else -> AppCompatDelegate.MODE_NIGHT_FOLLOW_SYSTEM
            }
            prefs.edit().putInt("modo_tema", modo).apply()
            lbltema.text = "Tema actual: " + nombreTema(modo)

            // Aplica el tema a toda la aplicación (la pantalla se redibuja sola)
            AppCompatDelegate.setDefaultNightMode(modo)
        }

        btnvolver.setOnClickListener { finish() }
    }

    private fun nombreTema(modo: Int): String = when (modo) {
        AppCompatDelegate.MODE_NIGHT_NO -> "Claro"
        AppCompatDelegate.MODE_NIGHT_YES -> "Oscuro"
        else -> "Sistema"
    }
}
