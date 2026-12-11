import { Component, OnInit } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { ToastController } from '@ionic/angular';
import { SessionService, SesionUsuario } from '../services/session.service';

@Component({
  selector: 'app-detalle',
  templateUrl: './detalle.page.html',
  standalone: false,
})
export class DetallePage implements OnInit {
  itemId = '';
  nombre = '';
  estado = '';
  descripcion = '';
  notaGuardada = '';
  sesion: SesionUsuario | null = null;

  constructor(
    private route: ActivatedRoute,
    private router: Router,
    private sessionService: SessionService,
    private toastController: ToastController
  ) {}

  async ngOnInit() {
    this.itemId = this.route.snapshot.paramMap.get('id') ?? '';
    this.nombre = this.route.snapshot.queryParamMap.get('nombre') ?? 'Elemento sin nombre';
    this.estado = this.route.snapshot.queryParamMap.get('estado') ?? 'Sin estado';
    this.descripcion = this.route.snapshot.queryParamMap.get('descripcion') ?? '';

    this.sesion = await this.sessionService.obtenerSesion();
    this.notaGuardada = await this.sessionService.obtenerNota(this.itemId);
  }

  async guardarNota() {
    await this.sessionService.guardarNota(this.itemId, this.notaGuardada);
    const toast = await this.toastController.create({
      message: `Nota guardada en @capacitor/preferences para ID ${this.itemId}`,
      duration: 2000,
      color: 'success',
      position: 'top',
    });
    await toast.present();
  }

  async eliminarNota() {
    await this.sessionService.eliminarNota(this.itemId);
    this.notaGuardada = '';
    const toast = await this.toastController.create({
      message: 'Nota eliminada del almacenamiento local.',
      duration: 2000,
      color: 'warning',
      position: 'top',
    });
    await toast.present();
  }

  volverInicio() {
    this.router.navigateByUrl('/home');
  }
}
