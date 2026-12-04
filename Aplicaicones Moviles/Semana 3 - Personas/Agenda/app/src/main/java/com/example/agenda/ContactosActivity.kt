package com.example.agenda

import android.os.Bundle
import android.view.View
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.recyclerview.widget.LinearLayoutManager
import androidx.recyclerview.widget.RecyclerView
import com.android.volley.Request
import com.android.volley.toolbox.JsonObjectRequest
import com.android.volley.toolbox.Volley
import org.json.JSONException
import org.json.JSONObject

class ContactosActivity : AppCompatActivity() {

    private lateinit var rvContactos: RecyclerView
    private lateinit var txtEstado: TextView
    private lateinit var adapter: ContactoAdapter
    private val listaContactos = mutableListOf<Contacto>()
    private var codPersona: String = ""

    private val url = "http://10.0.2.2/ws26/contacto.php"

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_contactos)

        codPersona = intent.getStringExtra("cod_persona") ?: ""
        val nombrePersona = intent.getStringExtra("nombre_persona") ?: ""

        val txtTitulo = findViewById<TextView>(R.id.txt_titulo_contactos)
        if (nombrePersona.isNotEmpty()) {
            txtTitulo.text = "Contactos ($nombrePersona)"
        }

        rvContactos = findViewById(R.id.rv_contactos)
        txtEstado = findViewById(R.id.txt_estado_lista)
        val btnRecargar = findViewById<Button>(R.id.btn_recargar)
        val btnNuevo = findViewById<Button>(R.id.btn_nuevo_contacto)

        rvContactos.layoutManager = LinearLayoutManager(this)
        adapter = ContactoAdapter(
            listaContactos,
            onEditarClick = { contacto, posicion ->
                mostrarDialogoContacto(contacto, posicion)
            },
            onEliminarClick = { contacto, posicion ->
                confirmarEliminacion(contacto, posicion)
            }
        )
        rvContactos.adapter = adapter

        btnRecargar.setOnClickListener { cargarContactos() }
        btnNuevo.setOnClickListener { mostrarDialogoContacto(null, -1) }

        cargarContactos()
    }

    private fun cargarContactos() {
        txtEstado.visibility = View.VISIBLE
        txtEstado.text = "Cargando contactos..."

        val datos = JSONObject()
        datos.put("accion", "listar")
        if (codPersona.isNotEmpty()) {
            datos.put("cod_persona", codPersona)
        }

        val rq = Volley.newRequestQueue(this)
        val jsor = JsonObjectRequest(
            Request.Method.POST,
            url,
            datos,
            { response ->
                try {
                    if (response.getBoolean("estado")) {
                        val jsonArray = response.getJSONArray("contactos")
                        listaContactos.clear()

                        for (i in 0 until jsonArray.length()) {
                            val obj = jsonArray.getJSONObject(i)
                            listaContactos.add(
                                Contacto(
                                    codContacto = obj.getString("cod_contacto"),
                                    nomContacto = obj.optString("nom_contacto", obj.optString("nombre", "")),
                                    apeContacto = obj.optString("ape_contacto", ""),
                                    telefono = obj.getString("telefono"),
                                    email = obj.optString("email", "")
                                )
                            )
                        }

                        adapter.notifyDataSetChanged()
                        if (listaContactos.isEmpty()) {
                            txtEstado.visibility = View.VISIBLE
                            txtEstado.text = "No tienes contactos registrados. Presiona '+ Nuevo' para agregar uno."
                        } else {
                            txtEstado.visibility = View.GONE
                        }
                    } else {
                        txtEstado.visibility = View.VISIBLE
                        txtEstado.text = "No se pudieron obtener los contactos"
                    }
                } catch (e: JSONException) {
                    txtEstado.visibility = View.VISIBLE
                    txtEstado.text = "Error al procesar datos JSON"
                }
            },
            { error ->
                txtEstado.visibility = View.VISIBLE
                txtEstado.text = "Error de red: Verifique que MAMP esté encendido"
                Toast.makeText(this, "Error de conexión: ${error.message}", Toast.LENGTH_LONG).show()
            }
        )
        rq.add(jsor)
    }

    // Diálogo reutilizable para Crear o Editar un contacto
    private fun mostrarDialogoContacto(contacto: Contacto?, posicion: Int) {
        val esEdicion = contacto != null
        val layout = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(48, 24, 48, 12)
        }

        val etNombre = EditText(this).apply {
            hint = "Nombre"
            setText(contacto?.nomContacto ?: "")
        }
        val etApellido = EditText(this).apply {
            hint = "Apellido"
            setText(contacto?.apeContacto ?: "")
        }
        val etTelefono = EditText(this).apply {
            hint = "Teléfono"
            setText(contacto?.telefono ?: "")
        }
        val etEmail = EditText(this).apply {
            hint = "Correo electrónico"
            setText(contacto?.email ?: "")
        }

        layout.addView(etNombre)
        layout.addView(etApellido)
        layout.addView(etTelefono)
        layout.addView(etEmail)

        AlertDialog.Builder(this)
            .setTitle(if (esEdicion) "Editar Contacto" else "Nuevo Contacto")
            .setView(layout)
            .setPositiveButton(if (esEdicion) "Guardar Cambios" else "Agregar") { _, _ ->
                val nom = etNombre.text.toString().trim()
                val ape = etApellido.text.toString().trim()
                val tel = etTelefono.text.toString().trim()
                val ema = etEmail.text.toString().trim()

                if (nom.isEmpty() || tel.isEmpty()) {
                    Toast.makeText(this, "Nombre y teléfono son obligatorios", Toast.LENGTH_SHORT).show()
                    return@setPositiveButton
                }

                if (esEdicion) {
                    actualizarContacto(contacto!!, posicion, nom, ape, tel, ema)
                } else {
                    insertarContacto(nom, ape, tel, ema)
                }
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun insertarContacto(nom: String, ape: String, tel: String, ema: String) {
        val datos = JSONObject()
        datos.put("accion", "insertar")
        datos.put("nombre", nom)
        datos.put("apellido", ape)
        datos.put("telefono", tel)
        datos.put("email", ema)
        datos.put("cod_persona", if (codPersona.isNotEmpty()) codPersona else "1")

        val rq = Volley.newRequestQueue(this)
        val jsor = JsonObjectRequest(
            Request.Method.POST,
            url,
            datos,
            { response ->
                Toast.makeText(this, response.optString("mensaje", "Listo"), Toast.LENGTH_SHORT).show()
                if (response.optBoolean("estado", false)) {
                    cargarContactos()
                }
            },
            { error ->
                Toast.makeText(this, "Error de red: ${error.message}", Toast.LENGTH_LONG).show()
            }
        )
        rq.add(jsor)
    }

    private fun actualizarContacto(
        contacto: Contacto,
        posicion: Int,
        nom: String,
        ape: String,
        tel: String,
        ema: String
    ) {
        val datos = JSONObject()
        datos.put("accion", "actualizar")
        datos.put("cod_contacto", contacto.codContacto)
        datos.put("nombre", nom)
        datos.put("apellido", ape)
        datos.put("telefono", tel)
        datos.put("email", ema)

        val rq = Volley.newRequestQueue(this)
        val jsor = JsonObjectRequest(
            Request.Method.POST,
            url,
            datos,
            { response ->
                try {
                    Toast.makeText(this, response.getString("mensaje"), Toast.LENGTH_SHORT).show()
                    if (response.getBoolean("estado")) {
                        contacto.nomContacto = nom
                        contacto.apeContacto = ape
                        contacto.telefono = tel
                        contacto.email = ema
                        adapter.notifyItemChanged(posicion)
                    }
                } catch (e: JSONException) {
                    Toast.makeText(this, "Error al procesar respuesta", Toast.LENGTH_SHORT).show()
                }
            },
            { error ->
                Toast.makeText(this, "Error de red al actualizar: ${error.message}", Toast.LENGTH_LONG).show()
            }
        )
        rq.add(jsor)
    }

    private fun confirmarEliminacion(contacto: Contacto, posicion: Int) {
        AlertDialog.Builder(this)
            .setTitle("Confirmar eliminación")
            .setMessage("¿Está seguro de eliminar a ${contacto.nombreCompleto} (${contacto.telefono})?")
            .setPositiveButton("Sí, eliminar") { _, _ ->
                eliminarContacto(contacto, posicion)
            }
            .setNegativeButton("Cancelar", null)
            .show()
    }

    private fun eliminarContacto(contacto: Contacto, posicion: Int) {
        val datos = JSONObject()
        datos.put("accion", "eliminar")
        datos.put("cod_contacto", contacto.codContacto)

        val rq = Volley.newRequestQueue(this)
        val jsor = JsonObjectRequest(
            Request.Method.POST,
            url,
            datos,
            { response ->
                try {
                    if (response.getBoolean("estado")) {
                        listaContactos.removeAt(posicion)
                        adapter.notifyItemRemoved(posicion)
                        Toast.makeText(this, response.getString("mensaje"), Toast.LENGTH_SHORT).show()

                        if (listaContactos.isEmpty()) {
                            txtEstado.visibility = View.VISIBLE
                            txtEstado.text = "No tienes contactos registrados"
                        }
                    } else {
                        Toast.makeText(this, response.getString("mensaje"), Toast.LENGTH_SHORT).show()
                    }
                } catch (e: JSONException) {
                    Toast.makeText(this, "Error al procesar respuesta", Toast.LENGTH_SHORT).show()
                }
            },
            { error ->
                Toast.makeText(this, "Error de red al eliminar: ${error.message}", Toast.LENGTH_LONG).show()
            }
        )
        rq.add(jsor)
    }
}
