import io, os

BASE = r"D:\Horizon\src"
p = os.path.join(BASE, "views", "MePage.vue")
with io.open(p, "r", encoding="utf-8") as f:
    t = f.read()

# 图标导入
t = t.replace("  albumsOutline,", "  albumsOutline,\n  phonePortraitOutline,")

# 状态
t = t.replace("const updatePushOn = ref(localStorage.getItem('hz:update-push') !== '0');",
              "const updatePushOn = ref(localStorage.getItem('hz:update-push') !== '0');\nconst hapticsOn = ref(localStorage.getItem('hz:haptics') !== '0');")

# 开关处理
t = t.replace("function onToggleUpdatePush(ev: CustomEvent): void {", """function onToggleHaptics(ev: CustomEvent): void {
  hapticsOn.value = !!(ev.detail as { checked: boolean }).checked;
  localStorage.setItem('hz:haptics', hapticsOn.value ? '1' : '0');
  if (hapticsOn.value) void impact('light');
  void showToast(hapticsOn.value ? '已开启震动反馈' : '已关闭震动反馈');
}

function onToggleUpdatePush(ev: CustomEvent): void {""")

# 设置项：放在“更新推送”之后
anchor = """            <div class="item static">
              <ion-icon :icon="informationCircleOutline" />
              <span class="grow">版本</span>"""
add = """            <div class="item static">
              <ion-icon :icon="phonePortraitOutline" />
              <span class="grow">震动反馈</span>
              <span class="ctl"><ion-toggle :checked="hapticsOn" @ionChange="onToggleHaptics" /></span>
            </div>

""" + anchor
if anchor in t:
    t = t.replace(anchor, add, 1)
else:
    print("MISS anchor for haptics toggle")

with io.open(p, "w", encoding="utf-8", newline="") as f:
    f.write(t)
print("haptics toggle added")

# 版本 0.5.5
pkg = r"D:\Horizon\package.json"
with io.open(pkg, "r", encoding="utf-8") as f:
    j = f.read()
j = j.replace('"version": "0.5.4"', '"version": "0.5.5"')
with io.open(pkg, "w", encoding="utf-8", newline="") as f:
    f.write(j)
print("version 0.5.5")
