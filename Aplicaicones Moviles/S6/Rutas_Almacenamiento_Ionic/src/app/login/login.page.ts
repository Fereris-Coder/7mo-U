import { Component, OnInit } from '@angular/core';
import { Router } from '@angular/router';
import { ToastController } from '@ionic/angular';
import { SessionService } from '../services/session.service';

@Component({
  selector: 'app-login',
  templateUrl: './login.page.html',
  standalone: false,
})
export class LoginPage implements OnInit {
  usuario = 'Felipe Ricaurte';
  rol = 'Estudiante';
  correo = 'felipers33@uniandes.edu.ec';

  constructor(
    private sessionService: SessionService,
    private router: Router,
    private toastController: ToastController
  ) {}

  async ngOnInit() {
    const activo = await this.sessionService.estaAutenticado();
    if (activo) {
      await this.router.navigateByUrl('/home', { replaceUrl: true });
    }
  }

  async iniciarSesion() {
    if (!this.usuario.trim() || !this.correo.trim()) {
      const toast = await this.toastController.create({
        message: 'Ingresa tu nombre de usuario y correo institucional.',
        duration: 2000,
        color: 'warning',
        position: 'top',
      });
      await toast.present();
      return;
    }

    await this.sessionService.guardarSesion(this.usuario, this.rol, this.correo);

    const toast = await this.toastController.create({
      message: `Sesión guardada en @capacitor/preferences para ${this.usuario}`,
      duration: 2000,
      color: 'success',
      position: 'top',
    });
    await toast.present();

    await this.router.navigateByUrl('/home', { replaceUrl: true });
  }
}
