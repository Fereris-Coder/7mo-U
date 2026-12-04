package com.example.agenda

import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.Button
import android.widget.ImageView
import android.widget.TextView
import androidx.recyclerview.widget.RecyclerView

class ContactoAdapter(
    private val listaContactos: MutableList<Contacto>,
    private val onEditarClick: (Contacto, Int) -> Unit,
    private val onEliminarClick: (Contacto, Int) -> Unit
) : RecyclerView.Adapter<ContactoAdapter.ContactoViewHolder>() {

    class ContactoViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
        val imgFoto: ImageView = itemView.findViewById(R.id.img_foto)
        val txtNombre: TextView = itemView.findViewById(R.id.txt_nombre_contacto)
        val txtTelefono: TextView = itemView.findViewById(R.id.txt_telefono_contacto)
        val btnEditar: Button = itemView.findViewById(R.id.btn_editar)
        val btnEliminar: Button = itemView.findViewById(R.id.btn_eliminar)
    }

    override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): ContactoViewHolder {
        val vista = LayoutInflater.from(parent.context)
            .inflate(R.layout.item_contacto, parent, false)
        return ContactoViewHolder(vista)
    }

    override fun onBindViewHolder(holder: ContactoViewHolder, position: Int) {
        val contacto = listaContactos[position]

        holder.imgFoto.setImageResource(android.R.drawable.ic_menu_myplaces)
        holder.txtNombre.text = contacto.nombreCompleto
        holder.txtTelefono.text = "Tel: ${contacto.telefono}"

        holder.btnEditar.setOnClickListener {
            val posActual = holder.bindingAdapterPosition
            if (posActual != RecyclerView.NO_POSITION) {
                onEditarClick(listaContactos[posActual], posActual)
            }
        }

        holder.btnEliminar.setOnClickListener {
            val posActual = holder.bindingAdapterPosition
            if (posActual != RecyclerView.NO_POSITION) {
                onEliminarClick(listaContactos[posActual], posActual)
            }
        }
    }

    override fun getItemCount(): Int = listaContactos.size
}
