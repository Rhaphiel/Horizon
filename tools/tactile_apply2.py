import io, os

BASE = r"D:\Horizon\src"

def rw(path, pairs):
    full = os.path.join(BASE, path)
    with io.open(full, "r", encoding="utf-8") as f:
        t = f.read()
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new, 1)
        else:
            print("MISS:", path, "|", old[:60].replace("\n", "\\n"))
    with io.open(full, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    print("edited:", path)

# ---------- TabsPage：切换时轻触 ----------
rw("views/TabsPage.vue", [
    ("const route = useRoute();", "const route = useRoute();"),
])

# ---------- MePage ----------
rw("views/MePage.vue", [
    ('<button type="button" @click="pick">\n          <ion-icon :icon="cameraOutline" />',
     '<button type="button" class="tap-soft" @click="pick">\n          <ion-icon :icon="cameraOutline" />'),
    ('<button type="button" @click="openRename">\n          <ion-icon :icon="pencilOutline" />',
     '<button type="button" class="tap-soft" @click="openRename">\n          <ion-icon :icon="pencilOutline" />'),
    ('<button type="button" @click="settingsOpen = true">\n          <ion-icon :icon="settingsOutline" />',
     '<button type="button" class="tap-soft" @click="settingsOpen = true">\n          <ion-icon :icon="settingsOutline" />'),
    ('<button class="item" type="button" @click="appearanceOpen = true">',
     '<button class="item tap-soft" type="button" @click="appearanceOpen = true">'),
    ('<button v-if="horizonId === 100001" class="item" type="button" @click="overviewOpen = true">',
     '<button v-if="horizonId === 100001" class="item tap-soft" type="button" @click="overviewOpen = true">'),
    ('<button class="item" type="button" @click="privacyOpen = true">',
     '<button class="item tap-soft" type="button" @click="privacyOpen = true">'),
    ('<button class="item danger" type="button" @click="onLogout">',
     '<button class="item danger tap-soft" type="button" @click="onLogout">'),
    ('<button class="item danger" type="button" @click="deleteAccount">',
     '<button class="item danger tap-soft" type="button" @click="deleteAccount">'),
    ("function onLogout(): void { void logout(); }", "function onLogout(): void {\n  void warn();\n  void logout();\n}"),
    ("async function onCropped(blob: Blob): Promise<void> {", "async function onCropped(blob: Blob): Promise<void> {\n  void impact('light');"),
])

# ---------- FriendsPage ----------
rw("views/FriendsPage.vue", [
    ("import { db } from '@/lib/supabase';", "import { db } from '@/lib/supabase';\nimport { success, warn } from '@/lib/tactile';"),
    ('<ion-button v-if="!friendState.relations[u.id]" slot="end" size="small" fill="outline" @click="add(u.id)">',
     '<ion-button v-if="!friendState.relations[u.id]" slot="end" size="small" fill="outline" class="tap" @click="add(u.id)">'),
    ('<ion-button slot="end" size="small" fill="outline" @click="accept(f.rowId)">同意</ion-button>',
     '<ion-button slot="end" size="small" fill="outline" class="tap" @click="accept(f.rowId)">同意</ion-button>'),
    ('<ion-button slot="end" size="small" fill="clear" color="danger" @click="removeFriend(f)">删除</ion-button>',
     '<ion-button slot="end" size="small" fill="clear" color="danger" class="tap" @click="removeFriend(f)">删除</ion-button>'),
])

# ---------- GroupInfoPage ----------
rw("views/GroupInfoPage.vue", [
    ("import { db } from '@/lib/supabase';", "import { db } from '@/lib/supabase';\nimport { impact, tap, warn } from '@/lib/tactile';"),
    ('<button type="button" :disabled="muteBusy" @click="toggleMute">',
     '<button type="button" class="tap-soft" :disabled="muteBusy" @click="toggleMute">'),
    ('<button type="button" class="danger" @click="leave">',
     '<button type="button" class="danger tap-soft" @click="leave">'),
    ("function toggleMute(", "function toggleMute("),
])

# ---------- LoginPage ----------
rw("views/LoginPage.vue", [
    ("import { db } from '@/lib/supabase';", "import { db } from '@/lib/supabase';\nimport { impact } from '@/lib/tactile';"),
    ('<ion-button expand="block" size="large" :disabled="busy" @click="submit">',
     '<ion-button expand="block" size="large" class="tap" :disabled="busy" @click="submit">'),
])

# ---------- UpdateModal ----------
rw("components/UpdateModal.vue", [
    ('<ion-button', '<ion-button class="tap"'),
])
