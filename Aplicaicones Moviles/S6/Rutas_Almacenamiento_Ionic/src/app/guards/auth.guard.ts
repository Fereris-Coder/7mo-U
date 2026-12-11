import { inject } from '@angular/core';
import { CanActivateFn, Router } from '@angular/router';
import { SessionService } from '../services/session.service';

export const authGuard: CanActivateFn = async () => {
  const sessionService = inject(SessionService);
  const router = inject(Router);

  const activo = await sessionService.estaAutenticado();
  if (activo) {
    return true;
  }

  return router.createUrlTree(['/login']);
};
