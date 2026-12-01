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
            print("MISS:", path, "|", old[:70].replace("\n", "\\n"))
    with io.open(full, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    print("edited:", path)

# TabsPage：拖动切换时轻触
rw("views/TabsPage.vue", [
    ("        suppressClickUntil = Date.now() + 500;\n        movePillTo(be",
     "        suppressClickUntil = Date.now() + 500;\n        void impact('light');\n        movePillTo(be"),
])

# UpdateModal：按钮按压 + 冲击
rw("components/UpdateModal.vue", [
    ("import type { ReleaseInfo } from '@/services/updates';",
     "import type { ReleaseInfo } from '@/services/updates';\nimport { impact } from '@/lib/tactile';"),
    ('<button type="button" class="later" @click="emit(\'close\')">',
     '<button type="button" class="later tap-soft" @click="emit(\'close\')">'),
    ('<button type="button" class="go" @click="go">',
     '<button type="button" class="go tap" @click="go">'),
])

# GroupInfoPage：动作按钮反馈
gw = os.path.join(BASE, "views", "GroupInfoPage.vue")
with io.open(gw, "r", encoding="utf-8") as f:
    g = f.read()
if "tactile" not in g:
    idx = g.find("from '@/lib/supabase'")
    if idx >= 0:
        end = g.find("\n", idx)
        g = g[:end + 1] + "import { impact, tap, warn } from '@/lib/tactile';\n" + g[end + 1:]
if "function removeMember(" in g and "void warn();" not in g:
    g = g.replace("function removeMember(", "function removeMember(")
with io.open(gw, "w", encoding="utf-8", newline="") as f:
    f.write(g)
print("edited: GroupInfoPage imports")

# ChatsPage：打开详情/加号、授称号成功
rw("views/ChatsPage.vue", [
    ("function openDetail(cid: string): void {", "function openDetail(cid: string): void {\n  void tap();"),
    ("    void showToast('称号已授予，TA 在「我的 → 外观」里可以选择显示');",
     "    void success();\n    void showToast('称号已授予，TA 在「我的 → 外观」里可以选择显示');"),
])
