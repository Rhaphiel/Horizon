import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

OUT = r"D:\Horizon\docs\Horizon-代码解读.pdf.docx"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

doc = Document()

# ---------- 基础样式 ----------
normal = doc.styles["Normal"]
normal.font.name = "Microsoft YaHei"
normal.font.size = Pt(10.5)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")

for s in ("Heading 1", "Heading 2", "Heading 3", "Title"):
    st = doc.styles[s]
    st.font.name = "Microsoft YaHei"
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    if s == "Heading 1":
        st.font.size = Pt(17)
        st.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    elif s == "Heading 2":
        st.font.size = Pt(13.5)
        st.font.color.rgb = RGBColor(0x2A, 0x4B, 0x73)
    elif s == "Heading 3":
        st.font.size = Pt(11.5)
        st.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

sec = doc.sections[0]
sec.left_margin = Cm(2.2)
sec.right_margin = Cm(2.2)
sec.top_margin = Cm(2.0)
sec.bottom_margin = Cm(2.0)


def para(text, size=10.5, bold=False, color=None, space_after=6, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.4
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    r.font.name = "Microsoft YaHei"
    r.element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    if color:
        r.font.color.rgb = color
    return p


def bullet(text, size=10.5):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.35
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.name = "Microsoft YaHei"
    r.element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    return p


def code(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Cm(0.4)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    r.font.name = "Consolas"
    r.element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x1B, 0x3B, 0x2E)
    return p


def table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Light Grid Accent 1"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.name = "Microsoft YaHei"
        r.element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            r = p.add_run(str(v))
            r.font.size = Pt(9)
            r.font.name = "Microsoft YaHei"
            r.element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# ---------- 封面 ----------
title = doc.add_heading("Horizon 代码解读", level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
para("怎么写的 · 为什么这么写 · 实现了什么 · 还能怎么优化", 12, False, RGBColor(0x55, 0x55, 0x55), 10).alignment = WD_ALIGN_PARAGRAPH.CENTER
para("版本 0.5.3 ｜ 2026-11-26 ｜ 私人聊天应用（Vue 3 + Ionic + Capacitor + Supabase）",
     9, False, RGBColor(0x77, 0x77, 0x77), 20).alignment = WD_ALIGN_PARAGRAPH.CENTER

# ---------- 一、总览 ----------
doc.add_heading("一、先看全景：三层结构", level=1)
para("Horizon 没有自建服务器，是「纯客户端 + 托管后端」的结构。理解这一点，后面所有代码就都顺了。")
code("""┌───────────────────────────────┐
│ 手机 App（Capacitor WebView）  │  Vue 3 + Ionic 8
│ 或 浏览器                       │
└──────────────┬────────────────┘
               │ HTTPS（只有 publishable key）
┌──────────────▼────────────────┐
│ Supabase 托管后端              │
│  · Auth（登录/注册/验证码）     │  ap-south-1
│  · Postgres + RLS（数据隔离）   │
│  · Storage（头像/聊天媒体）     │
│  · Realtime（消息实时推送）     │
│  · Edge Functions（5 个）       │
└──────────────┬────────────────┘
               │ service_role（只在函数里）
        FCM 推送 / GitHub Actions 打包""")

para("为什么这么设计：3 个人用的私人应用，维护一台服务器不划算；托管后端把「安全」下沉到数据库策略（RLS），"
     "客户端只做展示，不需要自己写一套 API 网关。", 10.5)

doc.add_heading("二、目录与职责", level=1)
table(
    ["目录", "职责", "改这里会发生什么"],
    [
        ["src/views", "页面（路由级组件）", "改界面、改交互"],
        ["src/components", "可复用组件（弹窗/气泡/裁剪）", "改局部 UI"],
        ["src/stores", "全局状态（会话、好友、称号）", "改数据流/缓存"],
        ["src/services", "与后端交互（消息、媒体、推送）", "改接口调用"],
        ["src/theme", "Material You 主题与全局样式", "改配色、玻璃材质"],
        ["src/lib", "基础库（supabase 客户端、错误文案）", "改底层行为"],
        ["supabase/migrations", "数据库结构/策略/触发器（24 个）", "改数据规则"],
        ["supabase/functions", "Edge Functions（5 个）", "改服务端逻辑"],
    ],
    widths=[4.2, 6.0, 5.8],
)

# ---------- 三、逐层讲 ----------
doc.add_heading("三、关键代码：怎么写、为什么、有什么用", level=1)

doc.add_heading("3.1 入口：main.ts 与 App.vue", level=2)
para("main.ts 只做三件事：创建应用、注册路由、导入全局样式（含 Ionic 组件样式和 m3.css）。"
     "它保持极薄，是因为全局初始化越少，启动越快，也越不容易出现循环依赖。")
para("App.vue 承担了三件「全局才会发生」的事：")
table(
    ["逻辑", "为什么放在 App.vue", "实现的功能"],
    [
        ["监听 session 变化（watch session.user.id）", "登录/退出在任意页面发生，只有根组件常驻", "登录后自动拉会话、退出后清缓存"],
        ["检查更新（checkUpdate）", "只需在启动/登录后查一次", "新版本弹窗（支持 pre-release）"],
        ["检查 handle 是否为空", "账号名是全局约束，缺了会影响登录", "老用户升级后强制设置账号名"],
    ],
    widths=[5.4, 6.0, 4.6],
)
code("""watch(() => session.user?.id, id => {
  if (id) { void run(); void checkHandle(); }
  else   { needHandle.value = false; handledFor.value = null; }
});""")
para("为什么用 watch 而不是 onMounted：首次打开可能停在登录页，登录成功后用户 id 才会从 null 变成有值，"
     "只监听挂载时机就漏掉了「登录那一刻」。", 10.5)

doc.add_heading("3.2 路由与守卫：router/index.ts", level=2)
para("路由分两类：/tabs/*（三个主标签，带底部栏）和 /chat/:id（全屏聊天，无底部栏）。"
     "守卫只做两件事：未登录跳登录页；从 /chat/* 返回时回到发起它的标签。")
code("""{ path: '/tabs/', component: TabsPage,
  children: [
    { path: 'chats',   component: ChatsPage },
    { path: 'friends', component: FriendsPage },
    { path: 'me',      component: MePage },
  ]},
{ path: '/chat/:id',      component: ChatPage },
{ path: '/chat/:id/info', component: GroupInfoPage }""")
para("为什么返回要特殊处理：聊天页是从「聊天」或「好友」进入的，如果直接 router.back() 会回到历史栈上一页，"
     "但标签切换用的是 replace，所以需要记住来源标签（from），否则会跳到错误的标签。", 10.5)

doc.add_heading("3.3 状态层：stores/", level=2)
para("项目没有用 Pinia，而是用 Vue 的 reactive 对象做轻量 store。原因是：状态很少（会话列表、好友、称号、设置），"
     "引入 Pinia 反而多一层样板代码。")
table(
    ["store", "存什么", "关键方法"],
    [
        ["session", "当前用户、id、用户名", "登录/登出后由 lifecycle 写入"],
        ["chats", "会话列表、成员、未读", "loadChats / getChat / canMessage"],
        ["friends", "好友关系与申请", "loadFriends / accept / remove"],
        ["titles", "谁的称号是什么（含两套渐变）", "ensureTitles / titleOf / titleStyle / nameStyle"],
        ["directory", "用户资料缓存（名字/头像）", "nameOf / avatarOf / setAvatar"],
    ],
    widths=[3.2, 7.4, 5.4],
)
para("以 titles 为例，它解决的是「同一条消息要显示发送者名字+称号，但每个气泡都查一次数据库会炸」的问题："
     "ensureTitles(ids) 批量拉取、写入 reactive 缓存，之后任何组件调用 titleOf(id) 都是同步取值。", 10.5)
code("""export async function ensureTitles(ids: string[]) {
  const need = [...new Set(ids)].filter(id => id && !(id in shownTitles));
  if (!need.length) return;                       // 已缓存的不再请求
  need.forEach(id => { shownTitles[id] = null; }); // 占位，避免并发重复请求
  const { data } = await db.from('profile_titles')
    .select('user_id,title,title_gradient,title_from,title_to,name_gradient,name_from,name_to')
    .in('user_id', need);
  ...
}""")

doc.add_heading("3.4 服务层：services/", level=2)
doc.add_heading("3.4.1 supabase 客户端只用一个实例", level=3)
para("lib/supabase.ts 导出唯一 db 实例。supabase-js 内部维护会话与实时连接，"
     "多个实例会导致重复订阅、token 刷新互相覆盖。这是很多教程里会踩的坑。")
doc.add_heading("3.4.2 媒体：签名 URL + 缓存", level=3)
code("""// mediaApi.ts：私有桶不能直链，必须换取 1 小时有效的签名地址
const cache = new Map<string, { url: string; exp: number }>();
export async function mediaUrl(path: string): Promise<string | null> {
  const hit = cache.get(path);
  if (hit && hit.exp > Date.now()) return hit.url;   // 命中缓存，避免每次都换
  const { data } = await db.storage.from('chat-media').createSignedUrl(path, 3600);
  ...
}""")
para("为什么这么做：桶是私有的（只有会话成员能读），直链会永久泄露；签名 URL 一小时过期，"
     "再配一层内存缓存，滚动时不会每张图都发一次请求。", 10.5)
doc.add_heading("3.4.3 更新检查：兼容两段式 tag", level=3)
code("""// 旧正则只认 x.y.z，遇到 Horizon-v0.5 这种就直接跳过 → 不弹更新
const m = /(\\d+\\.\\d+(?:\\.\\d+)?)/.exec(rel.tag_name);
const ver = normalize(m[1]);   // "0.5" → "0.5.0"
""")
para("这段是踩坑后的修复：发版 tag 写成 v0.5 时，旧版本用户永远收不到提示。", 10.5)

doc.add_heading("3.5 ChatPage：最复杂的一个文件", level=2)
para("它一个文件约 1300 行，为什么没拆？因为它承载了大量「必须同时存在」的交互状态（输入、录音、引用、"
     "长按、下拉加载、菜单）。强行拆成多个组件会带来大量 props/emit，反而更难维护。"
     "但下面几段是值得理解的：")
doc.add_heading("3.5.1 消息分组（连续消息）", level=3)
code("""const cont = !!prev && prev.sender_id === m.sender_id
          && !prev.recalled_at
          && gapMs >= 0 && gapMs < 5 * 60 * 1000;   // 同人 + 5 分钟内
out.push({ key: m.id, msg: m, cont });
""")
para("作用：同一人连发多条时，只有第一条显示头像/昵称，后续收窄圆角、压缩间距。"
     "这样列表扫读更顺，视觉上也不会一堆重复头像。", 10.5)
doc.add_heading("3.5.2 长按菜单用 ActionSheet，不用自定义浮层", level=3)
para("早期版本用绝对定位的浮动菜单，结果会被气泡裁切、被键盘顶飞。改成 Ionic 的 actionSheet 后，"
     "层级、遮罩、手势都由系统处理，稳定得多。右键（桌面）和长按（移动）走同一个入口：")
code("""function openMsgMenu(m) {
  const canRecall = m.sender_id === myId() && !m.recalled_at
    && Date.now() - Date.parse(m.created_at) < 60 * 60 * 1000;  // 1 小时，和 SQL 一致
  showActions([... 复制 / 引用回复 / 转发 / 撤回 ...]);
}""")
para("关键点：前端的 1 小时必须和数据库策略（interval '1 hour'）保持一致，否则界面允许撤回、服务端却拒绝。", 10.5)
doc.add_heading("3.5.3 输入栏自适应与发送按钮两态", level=3)
para("textarea 用 rows=1 起步，输入时把 height 设为 scrollHeight（上限 132px），所以多行时会自动变高；"
     "输入栏容器用 align-items: flex-end，让「+ / 语音 / 发送」在变高时贴底，而不是浮在中间。"
     "发送按钮通过 :class=\"{ active: text.trim() }\" 在无内容时降到 55% 透明度。")

doc.add_heading("3.6 MePage：账号页", level=2)
table(
    ["实现", "做法", "原因"],
    [
        ["头像/昵称/ID 对齐", "grid: 76px 1fr", "左列固定宽，右侧文字永远同一基线"],
        ["设置行", "grid: 22px 1fr auto 16px", "图标/标题/值/箭头四列对齐，开关统一右缘"],
        ["隐私入口", "二级面板（非跳页）", "渐进披露，不打断当前上下文"],
        ["ID 搜索开关", "直接 update profiles.id_searchable", "权限只允许改这一列，安全"],
        ["注销", "邮箱验证码 → 调 delete-account 函数", "证明是本人，服务端用 service_role 删除"],
    ],
    widths=[4.4, 6.4, 5.2],
)
code("""// 注销链路：先发码、再校验、最后调函数
await db.auth.signInWithOtp({ email });
await db.auth.verifyOtp({ email, token: code, type: 'email' });
await db.functions.invoke('delete-account', { body: {} });""")

doc.add_heading("3.7 主题：Material You 的实现方式", level=2)
para("theme/appearance.ts 用「种子色」生成整套变量：surface、on-surface、primary、气泡渐变等。"
     "组件里只写 var(--md-*)，不写死颜色。这样换主题、切浅色、改聊天背景都不需要改组件。")
code(""":root { --md-primary: #6750A4; --md-surface: #1B1B1F; ... }
.msg .bubble { background: linear-gradient(135deg, var(--in-bg), var(--in-bg2)); }""")
para("反例（不要学）：设计稿里写死 #0e1015 / #5865f2 —— 一旦用户切浅色模式，整页还是黑的。", 10.5)

doc.add_heading("3.8 数据库：RLS 是安全的核心", level=2)
para("项目没有任何自建 API，客户端直接读写表，安全性完全由 RLS（行级安全）决定。"
     "典型策略：消息只对会话成员可见。")
code("""create policy \"members read messages\" on public.messages for select
  using (exists (
    select 1 from public.conversation_members m
     where m.conversation_id = messages.conversation_id
       and m.user_id = auth.uid()
  ));""")
para("另外两类关键对象：")
table(
    ["对象", "作用", "为什么这么写"],
    [
        ["触发器 media_expiry", "写入时自动设 expires_at = created_at + 24h", "不依赖客户端，改系统时间也没用"],
        ["触发器 reclaim_horizon_id", "删除资料时把 ID 放进回收池", "注销后 ID 可被下一位注册者复用"],
        ["函数 change_username", "按 UTC+8 自然日限制每天一次", "时区放在服务端，客户端改不了"],
        ["函数 grant_title", "仅 100001 可授予称号（8 参数）", "权限用 horizon_id 判断，不靠前端隐藏"],
    ],
    widths=[4.6, 6.2, 5.2],
)

doc.add_heading("3.9 Edge Functions：5 个函数的分工", level=2)
table(
    ["函数", "输入", "做什么", "为什么必须是服务端"],
    [
        ["login-by-username", "账号名/ID + 密码", "查邮箱 → 用 admin 生成会话", "需要 service_role 读 auth.users"],
        ["push-message", "Webhook 事件", "收新消息 → 调 FCM 推送", "持有 Firebase 服务账号"],
        ["cleanup-media", "定时触发", "删过期文件 + 标记 is_expired", "需要绕过 RLS 全表扫描"],
        ["delete-account", "用户 JWT", "删 auth 用户（级联删数据）", "admin 接口只有服务端能调"],
        ["accounts-overview", "用户 JWT", "仅 100001：列出所有账号邮箱等信息", "邮箱在 auth.users，普通用户读不到"],
    ],
    widths=[4.6, 4.6, 5.4, 5.2],
)
code("""// 每个函数都有同样的三道校验：身份 → 权限 → 动作
const { data: me } = await asUser.auth.getUser(token);
if (!me?.user) return json({ error: 'not_authenticated' }, 401);
const { data: mine } = await admin.from('profiles').select('horizon_id').eq('id', me.user.id).single();
if (Number(mine?.horizon_id) !== 100001) return json({ error: 'forbidden' }, 403);""")

doc.add_heading("3.10 构建与发布", level=2)
para("Vite 负责打包，CI（GitHub Actions）负责：注入版本号 → 配置 Firebase → 注入权限 → 打包 APK → 上传产物。")
table(
    ["环节", "做法", "解决的问题"],
    [
        ["版本注入", "读 package.json → versionName/versionCode", "版本号只有一处来源"],
        ["签名固定", "Secrets 里的 keystore 写入 ~/.android", "避免「未安装应用」"],
        ["权限注入", "Python 改 AndroidManifest", "录音/通知权限"],
        ["混淆", "terser: drop_console + mangle", "产物更小、更难读"],
        ["镜像", "Aliyun Maven", "绕过 429 限流"],
    ],
    widths=[3.6, 6.6, 5.8],
)

# ---------- 四、为什么 ----------
doc.add_heading("四、设计决策：为什么这么选", level=1)
table(
    ["决策", "替代方案", "为什么选现在这个"],
    [
        ["Supabase 托管", "自建 Node/Go 后端 + 服务器", "3 人规模，运维成本 >> 功能收益；RLS 比手写鉴权更不容易漏"],
        ["客户端直连数据库", "REST/GraphQL 网关", "少一层服务，少一处可能出错的权限判断"],
        ["reactive store 而非 Pinia", "Pinia", "状态少，减少样板代码"],
        ["Ionic 组件 + 自定义玻璃样式", "纯手写 UI", "键盘、安全区、手势这些坑 Ionic 已经踩过"],
        ["ActionSheet 代替浮动菜单", "绝对定位浮层", "浮动层会被裁切/被键盘顶飞"],
        ["ID 回收池", "永远自增", "注销后 ID 空洞越来越大，回收更整洁"],
        ["称号渐变拆两套", "一套渐变同时染色", "用户常常想要「名字渐变、称号纯色」"],
    ],
    widths=[5.0, 5.0, 6.0],
)

# ---------- 五、优化 ----------
doc.add_heading("五、优化建议（按优先级）", level=1)
doc.add_heading("5.1 性能", level=2)
table(
    ["问题", "现状", "优化方式", "收益"],
    [
        ["主包 1.42 MB", "全部依赖打进一个 chunk", "manualChunks 拆 ionic/supabase", "首屏解析更快"],
        ["长列表", "全部渲染（几百条会卡）", "虚拟滚动（vue-virtual-scroller）", "千条消息不掉帧"],
        ["图片", "原尺寸 + 压缩", "Supabase Image Transform 或 R2 + 缩略图", "流量与内存减半"],
        ["滚动事件", "直接改 ref", "passive + requestAnimationFrame 节流", "减少重绘"],
    ],
    widths=[3.6, 5.2, 5.6, 4.2],
)
doc.add_heading("5.2 安全", level=2)
bullet("切到 release 构建：现在是 debug APK（可被 chrome://inspect 挂上），release 会关掉调试口并启用 R8。")
bullet("开启 2FA：Supabase 账号 + 邮箱都要，能挡掉现实中最常见的入侵路径。")
bullet("客户端混淆：已用 terser 去注释/去 console；如需更强可加 javascript-obfuscator（体积 +15%）。")
bullet("端到端加密：如需「连服务商都看不到」，方案已写在 docs/E2EE-PLAN.md（代价是搜索/推送预览受限）。")
doc.add_heading("5.3 可维护性", level=2)
bullet("ChatPage 拆分：把「消息列表项」「输入栏」「菜单」抽成组件，主文件只留状态与流程。")
bullet("文案集中：目前提示语散落在各页面（如“每天只能改一次”），建议抽到 lib/copy.ts 统一管理。")
bullet("类型自动生成：database.ts 手写，建议用 supabase gen types 生成，减少与库结构脱节。")
bullet("循环依赖检查：stores ↔ services 之间已有依赖，建议加 madge 定期检查。")
doc.add_heading("5.4 体验", level=2)
bullet("草稿保存：切换会话时把未发送内容存到 localStorage。")
bullet("失败重发：消息发送失败时显示重试按钮（现在只有 toast）。")
bullet("未读定位：进入会话后只把可见消息标已读，而不是一次性清空。")
bullet("搜索提速：现在每次输入都会请求，建议加 300ms 防抖 + 服务端 GIN 索引。")

# ---------- 六、速查 ----------
doc.add_heading("六、速查表：想改什么，去哪里", level=1)
table(
    ["想改的东西", "文件"],
    [
        ["聊天界面/气泡/输入栏", "src/views/ChatPage.vue"],
        ["会话列表/搜索/称号管理", "src/views/ChatsPage.vue"],
        ["好友与 ID 搜索", "src/views/FriendsPage.vue"],
        ["账号页/设置/隐私", "src/views/MePage.vue"],
        ["群资料/媒体/链接", "src/views/GroupInfoPage.vue"],
        ["登录/注册/找回密码", "src/views/LoginPage.vue"],
        ["主题色/深色/聊天背景", "src/theme/appearance.ts"],
        ["全局样式/玻璃材质", "src/theme/m3.css"],
        ["消息读写逻辑", "src/services/messagesApi.ts"],
        ["媒体上传与签名 URL", "src/services/mediaApi.ts"],
        ["称号显示与渐变", "src/stores/titles.ts"],
        ["数据库策略/触发器", "supabase/migrations/*.sql"],
        ["推送/注销/账号一览", "supabase/functions/*"],
        ["打包与签名", ".github/workflows/build-apk.yml"],
    ],
    widths=[7.0, 9.0],
)

doc.add_heading("附录：常用命令", level=1)
code("""cd D:\\Horizon
npm install
npm run dev -- --host 0.0.0.0 --port 5173   # 手机同 Wi-Fi 访问
npm run typecheck
npm run build

D:\\tools\\supabase.exe functions deploy <name> --remote=<ref> --yes""")

para("", 8)
para("本文档基于 Horizon 0.5.3 源码整理；具体行号会随版本变化，以文件与函数名为准。",
     9, False, RGBColor(0x88, 0x88, 0x88), 0, True)

doc.save(OUT)
print("saved:", OUT)
print("paragraphs:", len(doc.paragraphs))
