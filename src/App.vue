<template>
  <ion-app>
    <div v-if="!authReady" class="boot-splash">
      <div class="boot-logo">Horizon</div>
      <div class="boot-dot"><span></span><span></span><span></span></div>
    </div>
    <ion-router-outlet />

    
    <div class="notifyWrap">
      <div v-for="b in banners" :key="b.key" class="notify" @click="openBanner(b)">
        <div class="n-body">
          <div class="n-title">{{ b.title }}</div>
          <div class="n-text">{{ b.text }}</div>
        </div>
        <button class="n-x" type="button" @click.stop="dismissBanner(b.key)">×</button>
      </div>
    </div>

    
    <UpdateModal :open="!!updateInfo" :info="updateInfo" @close="closeUpdate" />

    
    <HandleModal :open="needHandle" @done="onHandleDone" />
  </ion-app>
</template>

<script setup lang="ts">import { computed, onMounted, ref, watch } from 'vue';
import { IonApp, IonRouterOutlet } from '@ionic/vue';
import { banners, dismissBanner, openBanner } from '@/services/notify';
import UpdateModal from '@/components/UpdateModal.vue';
import HandleModal from '@/components/HandleModal.vue';
import { checkUpdate } from '@/services/updates';
import type { ReleaseInfo } from '@/services/updates';
import { session } from '@/stores/session';
import { db } from '@/lib/supabase';
const authReady = computed(() => session.ready);
const updateInfo = ref<ReleaseInfo | null>(null);
const needHandle = ref(false);
const handledFor = ref<string | null>(null);
function closeUpdate(): void {
    updateInfo.value = null;
}
async function run(): Promise<void> {
    if (localStorage.getItem('hz:update-push') === '0')
        return;
    updateInfo.value = await checkUpdate();
}
async function checkHandle(): Promise<void> {
    const uid = session.user?.id;
    if (!uid || handledFor.value === uid)
        return;
    const { data, error } = await db.from('profiles').select('handle').eq('id', uid).maybeSingle();
    if (error || !data)
        return;
    if (!data.handle) {
        handledFor.value = uid;
        needHandle.value = true;
    }
}
function onHandleDone(): void {
    needHandle.value = false;
}
onMounted(() => {
    if (session.user) {
        void run();
        void checkHandle();
    }
});
watch(() => session.user?.id, id => {
    if (id) {
        void run();
        void checkHandle();
    }
    else {
        needHandle.value = false;
        handledFor.value = null;
    }
});
</script>

<style>
.boot-splash {
  position: fixed;
  inset: 0;
  z-index: 99999;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 14px;
  background: var(--md-surface, #121212);
  color: var(--md-on-surface, #eeeeee);
}
.boot-logo { font-size: 26px; font-weight: 700; letter-spacing: .04em; }
.boot-dot { display: flex; gap: 6px; }
.boot-dot span {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--md-primary, #8ab4f8);
  animation: bootPulse 1s infinite ease-in-out;
}
.boot-dot span:nth-child(2) { animation-delay: .15s; }
.boot-dot span:nth-child(3) { animation-delay: .3s; }
@keyframes bootPulse {
  0%, 100% { opacity: .25; transform: translateY(0); }
  50% { opacity: 1; transform: translateY(-3px); }
}
</style>