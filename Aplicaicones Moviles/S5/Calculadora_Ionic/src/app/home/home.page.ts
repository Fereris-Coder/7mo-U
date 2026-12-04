import { Component } from '@angular/core';
import { AlertController, ToastController } from '@ionic/angular';

export interface OperacionHistorial {
  id: number;
  expresion: string;
  resultado: string;
  hora: string;
}

type Operador = '+' | '-' | '×' | '÷' | '^';

@Component({
  selector: 'app-home',
  templateUrl: 'home.page.html',
  styleUrls: ['home.page.scss'],
  standalone: false,
})
export class HomePage {
  displayValue = '0';
  expresion = '';
  primerOperando: number | null = null;
  operador: Operador | null = null;
  esperandoSegundoOperando = false;
  recienCalculado = false;

  mostrarHistorial = false;
  historial: OperacionHistorial[] = [];
  private siguienteId = 1;

  constructor(
    private toastCtrl: ToastController,
    private alertCtrl: AlertController
  ) {}

  ingresarNumero(digito: string): void {
    if (this.recienCalculado) {
      this.displayValue = digito;
      this.expresion = '';
      this.recienCalculado = false;
      return;
    }

    if (this.esperandoSegundoOperando) {
      this.displayValue = digito;
      this.esperandoSegundoOperando = false;
      return;
    }

    if (this.displayValue.length >= 14) {
      this.mostrarToast('Máximo 14 dígitos permitidos', 'warning');
      return;
    }

    this.displayValue =
      this.displayValue === '0' ? digito : this.displayValue + digito;
  }

  ingresarDecimal(): void {
    if (this.recienCalculado) {
      this.displayValue = '0.';
      this.expresion = '';
      this.recienCalculado = false;
      return;
    }

    if (this.esperandoSegundoOperando) {
      this.displayValue = '0.';
      this.esperandoSegundoOperando = false;
      return;
    }

    if (!this.displayValue.includes('.')) {
      this.displayValue += '.';
    }
  }

  async seleccionarOperacion(siguienteOperador: Operador): Promise<void> {
    const valorActual = parseFloat(this.displayValue);
    if (isNaN(valorActual)) {
      return;
    }

    if (this.primerOperando === null) {
      this.primerOperando = valorActual;
    } else if (this.operador && !this.esperandoSegundoOperando) {
      const resultado = await this.ejecutarCalculo(
        this.primerOperando,
        valorActual,
        this.operador
      );
      if (resultado === null) {
        return;
      }
      this.displayValue = this.formatearNumero(resultado);
      this.primerOperando = resultado;
    }

    this.operador = siguienteOperador;
    this.expresion = `${this.formatearNumero(this.primerOperando)} ${siguienteOperador}`;
    this.esperandoSegundoOperando = true;
    this.recienCalculado = false;
  }

  async calcular(): Promise<void> {
    if (this.operador === null || this.primerOperando === null) {
      return;
    }

    const segundoOperando = parseFloat(this.displayValue);
    if (isNaN(segundoOperando)) {
      return;
    }

    const resultado = await this.ejecutarCalculo(
      this.primerOperando,
      segundoOperando,
      this.operador
    );

    if (resultado === null) {
      return;
    }

    const expresionCompleta = `${this.formatearNumero(this.primerOperando)} ${this.operador} ${this.formatearNumero(segundoOperando)}`;
    const resultadoFormateado = this.formatearNumero(resultado);

    this.expresion = `${expresionCompleta} =`;
    this.displayValue = resultadoFormateado;
    this.agregarAlHistorial(expresionCompleta, resultadoFormateado);

    this.primerOperando = null;
    this.operador = null;
    this.esperandoSegundoOperando = false;
    this.recienCalculado = true;
  }

  limpiar(): void {
    this.displayValue = '0';
    this.expresion = '';
    this.primerOperando = null;
    this.operador = null;
    this.esperandoSegundoOperando = false;
    this.recienCalculado = false;
    this.mostrarToast('Memoria borrada (CE)', 'primary');
  }

  async raizCuadrada(): Promise<void> {
    const valor = parseFloat(this.displayValue);
    if (isNaN(valor)) {
      return;
    }

    if (valor < 0) {
      await this.mostrarToast(
        'Error: No existe raíz cuadrada real de un número negativo',
        'danger'
      );
      return;
    }

    const resultado = Math.sqrt(valor);
    const expresionCompleta = `√(${this.formatearNumero(valor)})`;
    const resultadoFormateado = this.formatearNumero(resultado);

    this.expresion = `${expresionCompleta} =`;
    this.displayValue = resultadoFormateado;
    this.agregarAlHistorial(expresionCompleta, resultadoFormateado);

    this.primerOperando = null;
    this.operador = null;
    this.esperandoSegundoOperando = false;
    this.recienCalculado = true;
  }

  borrarUltimo(): void {
    if (this.recienCalculado || this.esperandoSegundoOperando) {
      return;
    }

    if (
      this.displayValue.length <= 1 ||
      (this.displayValue.length === 2 && this.displayValue.startsWith('-'))
    ) {
      this.displayValue = '0';
    } else {
      this.displayValue = this.displayValue.slice(0, -1);
    }
  }

  cambiarSigno(): void {
    const valor = parseFloat(this.displayValue);
    if (isNaN(valor) || valor === 0) {
      return;
    }
    this.displayValue = this.formatearNumero(valor * -1);
  }

  porcentaje(): void {
    const valor = parseFloat(this.displayValue);
    if (isNaN(valor)) {
      return;
    }
    this.displayValue = this.formatearNumero(valor / 100);
  }

  abrirHistorial(abierto: boolean): void {
    this.mostrarHistorial = abierto;
  }

  usarResultadoHistorial(item: OperacionHistorial): void {
    this.displayValue = item.resultado;
    this.expresion = '';
    this.primerOperando = null;
    this.operador = null;
    this.esperandoSegundoOperando = false;
    this.recienCalculado = false;
    this.mostrarHistorial = false;
  }

  async confirmarLimpiarHistorial(): Promise<void> {
    if (this.historial.length === 0) {
      return;
    }

    const alert = await this.alertCtrl.create({
      header: 'Limpiar historial',
      message: '¿Deseas eliminar todas las operaciones guardadas?',
      buttons: [
        {
          text: 'Cancelar',
          role: 'cancel',
        },
        {
          text: 'Eliminar',
          role: 'confirm',
          handler: () => {
            this.historial = [];
            this.mostrarToast('Historial limpiado correctamente', 'success');
          },
        },
      ],
    });

    await alert.present();
  }

  private async ejecutarCalculo(
    a: number,
    b: number,
    op: Operador
  ): Promise<number | null> {
    switch (op) {
      case '+':
        return a + b;
      case '-':
        return a - b;
      case '×':
        return a * b;
      case '÷':
        if (b === 0) {
          await this.mostrarToast(
            'Error: No es posible dividir para cero',
            'danger'
          );
          this.limpiar();
          return null;
        }
        return a / b;
      case '^':
        return Math.pow(a, b);
    }
  }

  private formatearNumero(valor: number): string {
    if (!isFinite(valor)) {
      return '0';
    }
    return String(parseFloat(valor.toPrecision(12)));
  }

  private agregarAlHistorial(expresion: string, resultado: string): void {
    const ahora = new Date();
    const hora = ahora.toLocaleTimeString([], {
      hour: '2-digit',
      minute: '2-digit',
    });

    this.historial.unshift({
      id: this.siguienteId++,
      expresion,
      resultado,
      hora,
    });

    if (this.historial.length > 20) {
      this.historial.pop();
    }
  }

  private async mostrarToast(
    mensaje: string,
    color: 'danger' | 'success' | 'warning' | 'primary' = 'danger'
  ): Promise<void> {
    const toast = await this.toastCtrl.create({
      message: mensaje,
      duration: 2200,
      position: 'top',
      color,
    });
    await toast.present();
  }
}
