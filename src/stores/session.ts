import { reactive } from 'vue';
import type { User } from '@supabase/supabase-js';
export const session = reactive({
    user: null as User | null,
    username: '',
    ready: false,
});
let release: (() => void) | null = null;
const gate = new Promise<void>(resolve => { release = resolve; });
export function markAuthReady(): void {
    if (session.ready)
        return;
    session.ready = true;
    release?.();
    release = null;
}
export function whenAuthReady(): Promise<void> {
    return session.ready ? Promise.resolve() : gate;
}
export const myId = (): string => session.user?.id ?? '';
