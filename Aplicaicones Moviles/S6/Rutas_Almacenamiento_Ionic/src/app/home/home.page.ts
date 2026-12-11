import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { ToastController } from '@ionic/angular';
import { SessionService, SesionUsuario } from '../services/session.service';

interface BloqueItem {
  id: string;
  nombre: string;
  estado: string;
  descripcion: string;
}

@Component({
  selector: 'app-home',
  templateUrl: 'home.page.html',
  styleUrls: ['home.page.scss'],
  standalone: false,
})
export class HomePage {
  sesion: SesionUsuario | null = null;

  elementos: BloqueItem[] = [
    {
      id: '101',
      nombre: 'Bloque A - Invernadero Norte',
      estado: 'Controlado',
      descripcion: 'Monitoreo preventivo de ácaros y trips en camas 1 a 12.',
    },
    {
      id: '102',
      nombre: 'Bloque B - Invernadero Central',
      estado: 'Alerta Leve',
      descripcion: 'Foco puntual de trips detectado en nave 2, cama 5.',
    },
    {
      id: '103',
      nombre: 'Bloque C - Postcosecha',
      estado: 'En Revisión',
      descripcion: 'Control de calidad sanitaria previo a empaque de exportación.',
    },
    {
      id: '104',
      nombre: 'Bloque D - Cultivo Nuevo',
      estado: 'Sin Novedad',
      descripcion: 'Inspección semanal programada con captura offline.',
    },
  ];

  constructor(
    private sessionService: SessionService,
    private router: Router,
    private toastController: ToastController
  ) {}

  async ionViewWillEnter() {
    this.sesion = await this.sessionService.obtenerSesion();
  }

  abrirDetalle(item: BloqueItem) {
    this.router.navigate(['/detalle', item.id], {
      queryParams: {
        nombre: item.nombre,
        estado: item.estado,
        descripcion: item.descripcion,
      },
    });
  }

  async cerrarSesion() {
    await this.sessionService.cerrarSesion();
    const toast = await this.toastController.create({
      message: 'Variables de sesión eliminadas. Redirigiendo a Login...',
      duration: 2000,
      color: 'medium',
      position: 'top',
    });
    await toast.present();
    await this.router.navigateByUrl('/login', { replaceUrl: true });
  }
}
