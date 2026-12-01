import { Capacitor } from '@capacitor/core';

type HapticsModule = typeof import('@capacitor/haptics');

let mod: HapticsModule | null = null;
let loading: Promise<HapticsModule | null> | null = null;

function enabled(): boolean {
  try {
    return localStorage.getItem('hz:haptics') !== '0';
  } catch {
    return true;
  }
}

async function load(): Promise<HapticsModule | null> {
  if (!Capacitor.isNativePlatform()) return null;
  if (mod) return mod;
  if (loading) return loading;
  loading = import('@capacitor/haptics')
    .then(m => {
      mod = m;
      return m;
    })
    .catch(() => null);
  return loading;
}

function vibrate(pattern: number | number[]): void {
  try {
    const nav = navigator as Navigator & { vibrate?: (p: number | number[]) => boolean };
    nav.vibrate?.(pattern);
  } catch {
    /* 忽略 */
  }
}

export async function tap(): Promise<void> {
  if (!enabled()) return;
  const m = await load();
  if (m) {
    try { await m.Haptics.selectionChanged(); return; } catch { /* 回退 */ }
  }
  vibrate(6);
}

export async function impact(style: 'light' | 'medium' | 'heavy' = 'light'): Promise<void> {
  if (!enabled()) return;
  const m = await load();
  if (m) {
    try {
      const map = { light: m.ImpactStyle.Light, medium: m.ImpactStyle.Medium, heavy: m.ImpactStyle.Heavy };
      await m.Haptics.impact({ style: map[style] });
      return;
    } catch { /* 回退 */ }
  }
  vibrate(style === 'heavy' ? [18, 30, 22] : style === 'medium' ? 14 : 8);
}

export async function success(): Promise<void> {
  if (!enabled()) return;
  const m = await load();
  if (m) {
    try { await m.Haptics.notification({ type: m.NotificationType.Success }); return; } catch { /* 回退 */ }
  }
  vibrate([10, 40, 10]);
}

export async function warn(): Promise<void> {
  if (!enabled()) return;
  const m = await load();
  if (m) {
    try { await m.Haptics.notification({ type: m.NotificationType.Warning }); return; } catch { /* 回退 */ }
  }
  vibrate([14, 50, 14]);
}

export async function longPress(): Promise<void> {
  await impact('medium');
}
