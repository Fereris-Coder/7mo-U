import { Injectable } from '@angular/core';
import { Preferences } from '@capacitor/preferences';

export interface SesionUsuario {
  usuario: string;
  rol: string;
  correo: string;
  fechaIngreso: string;
}

const KEY_SESION = 'uniandes_sesion_usuario';
const PREFIX_NOTA = 'uniandes_nota_item_';

@Injectable({
  providedIn: 'root',
})
export class SessionService {
  async guardarSesion(usuario: string, rol: string, correo: string): Promise<SesionUsuario> {
    const sesion: SesionUsuario = {
      usuario: usuario.trim(),
      rol,
      correo: correo.trim(),
      fechaIngreso: new Date().toLocaleString('es-EC'),
    };
    await Preferences.set({
      key: KEY_SESION,
      value: JSON.stringify(sesion),
    });
    return sesion;
  }

  async obtenerSesion(): Promise<SesionUsuario | null> {
    const { value } = await Preferences.get({ key: KEY_SESION });
    if (!value) {
      return null;
    }
    try {
      return JSON.parse(value) as SesionUsuario;
    } catch {
      return null;
    }
  }

  async estaAutenticado(): Promise<boolean> {
    const sesion = await this.obtenerSesion();
    return sesion !== null && sesion.usuario.length > 0;
  }

  async cerrarSesion(): Promise<void> {
    await Preferences.remove({ key: KEY_SESION });
  }

  async guardarNota(itemId: string, nota: string): Promise<void> {
    await Preferences.set({
      key: `${PREFIX_NOTA}${itemId}`,
      value: nota.trim(),
    });
  }

  async obtenerNota(itemId: string): Promise<string> {
    const { value } = await Preferences.get({ key: `${PREFIX_NOTA}${itemId}` });
    return value ?? '';
  }

  async eliminarNota(itemId: string): Promise<void> {
    await Preferences.remove({ key: `${PREFIX_NOTA}${itemId}` });
  }
}
