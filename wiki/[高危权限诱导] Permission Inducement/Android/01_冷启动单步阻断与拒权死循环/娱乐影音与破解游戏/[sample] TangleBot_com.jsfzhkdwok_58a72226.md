# [sample] TangleBot 2026 加壳变体伪装 4K IPTV PRO 全屏任意点击陷阱与 YouTube 休眠别名实测样本（com.jsfzhkdwok / 58a72226）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（`arm.StubApp` 强加壳 + Bootstrap 全屏任意点击 JS 陷阱 + 零文本密度 WebView + `YouTube` 休眠别名换壳）
* **活跃时间与地区**：2026 年（MalwareBazaar 实测样本 `MB_029`）· 土耳其、意大利及全球流媒体用户群（内嵌土耳其语与意大利语双语离线 HTML 诱导页及英语系统通知）
* **涉事软件与样本**：伪装应用 `4K IPTV PRO`（页内显示 `4K IP TV PRO`，盗用 Netflix、beIN SPORTS、EXXEN、BluTV、GAİN 商标）；休眠伪装别名 `MainActivityAlias`（`android:label="@string/app_alias_name"` = `YouTube`，独立图标 `ic_launcher_second`，初始 `enabled="false"`）；包名 `com.jsfzhkdwok.iaitibsyurmnq`（`targetSdkVersion=28`）；恶意家族 `TangleBot`（IPTV 银行远控系）；加壳结构 `arm.StubApp` + `lib/arm64-v8a/libarm_protect.so`（`extractDex / loadDex` 运行期解密无魔数 `assets/classes.dex`）；无障碍服务 `com.jsfzhkdwok.iaitibsyurmnq.Service.AccessibilityControllerService`（`excludeFromRecents=true`，配置全读屏 `canRetrieveWindowContent=true`、手势 `canPerformGestures=true`、按键过滤、截图与全局通配）；极简危险权限 `QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；明文离线 HTML 诱导页 `assets/index.html`、`assets/mfmoaphc.html`；SHA-256 `58a72226f0599cb766e8f4c547c454e5bdda69ad70935f47c6fb988ea32ea1dd`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TangleBot_58a72226f0599cb7.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：免费高清流媒体诱饵与极简权限伪装安装

* **行为序列与强迫交互**：
  1. 样本伪装为提供全球频道免费观看的流媒体播放器 `4K IPTV PRO`（页内盗用 Netflix、beIN SPORTS、EXXEN、BluTV、GAİN 等正版流媒体商标吸引下载）。
  2. 清单刻意仅声明 `QUERY_ALL_PACKAGES` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 两项低警戒权限，规避读取短信、外部存储等敏感权限安装提示；核心业务 DEX 经由 `arm.StubApp` 与 `libarm_protect.so` 加密隐藏于 `assets/classes.dex`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：全屏零文本密度 WebView 与「点哪都跳」强模态 JS 陷阱

* **行为序列与强迫交互**：
  1. 冷启动进入 `MainActivity` 加载内置离线 HTML 诱导页（依语言环境加载土耳其语 `assets/index.html` 或意大利语 `assets/mfmoaphc.html`）。
  2. 土耳其语页面 `#updatePopup` 通过 Bootstrap 参数 `$('#updatePopup').modal({backdrop: 'static', keyboard: false})` 彻底禁用返回键与点击背景关闭弹窗，同时在 `document.body` 上绑定全局点击事件调用 `window.Android.openAccessibility()`——受害者无论点击主按钮还是误触屏幕任何空白处，一律被强行拽往系统无障碍设置。
  3. 意大利语页面则将整块图文教程容器 `.els` 绑定 `onclick="Android.openAccessibility();"` 并内嵌 Base64 截图指引；真机实测加载意大利语页时，ViewTree 仅暴露 `1` 个 WebView 容器节点、文本密度为 `0`，页面视觉呈现「1 打开手机设置 → 2 选择无障碍→已安装应用 → 3 启用 4K IPTV PRO」及底部蓝色 `Continuare`（继续）按钮，必须点击按钮坐标 `[540, 1638]` 方能进入下一步。
* **真实诱骗原话 / 界面文案**：

> **【土耳其语离线诱导页文案（`assets/index.html#L91-121`，暴露复用「İnat Tv」盗版直播模板）】**
> * `"Video Oynatıcı Kapalı"`（视频播放器已关闭）
> * `"Ayarları açın"` / `"Erişilebilirlik kısmından \"İndirilen\" ya da \"Yüklenen\" kısmını açın."` / `"\"İnat Tv  Video Oynatıcısı\" seçeneğini aktif edin."`（打开设置 / 在无障碍栏目中打开「已下载」或「已安装」部分 / 启用「İnat Tv 视频播放器」选项）
> * `"Video Oynaticisi Aktif Et"`（激活视频播放器，操作按钮）
>
> **【意大利语离线诱导页文案（`assets/mfmoaphc.html` 与真机实测截图核验）】**
> * `"4K IP TV PRO"` / `"Trasmetti in streaming canali mondiali sul tuo telefono."`（4K IP TV PRO / 在你的手机上流式观看全球频道。）
> * `"Per utilizzare questa applicazione, segui le istruzioni e clicca sul pulsante \"Continuare\", quindi attiva i servizi 4K IP TV PRO."`（要使用此应用，请按照说明点击「Continuare」按钮，然后启用 4K IP TV PRO 服务。）
> * `"1 Apri le impostazioni del tuo telefono"` / `"2 Seleziona Accessibilità---> App installate"` / `"3 Attiva 4K IPTV PRO"`（1 打开手机设置 / 2 选择 无障碍 ---> 已安装应用 / 3 启用 4K IPTV PRO）
> * `"Continuare"`（继续，底部蓝色按钮）

![阶段 2 实景（本机实拍）：4K IP TV PRO 主界面加载意大利语图文引导 WebView，展示三步启用指引与蓝色 Continuare 按钮](../../../../assets/samples/android/58a72226f059_raw_frame.png)

#### 阶段 3：系统无障碍页双通知叠加催权与拒权常驻驻留

* **行为序列与强迫交互**：
  1. 点击 `Continuare` 后直接跳转系统 `Settings$AccessibilitySettingsActivity`（`DOWNLOADED APPS` 列表显示 `4K IPTV PRO Off`）。
  2. 跳转后 `+0.8s` 通知栏弹出英语寻路通知催促开启服务；到 `+2.0s` 时连续推送并叠加第二条完全相同的通知横幅强化紧迫感。
  3. 点进 `4K IPTV PRO` 服务详情页（描述显示 `4K IPTV PRO Accessibility Service`）并触发系统警告弹窗 `"Allow 4K IPTV PRO to have full control of your device?"`；真机测试点击 `Deny` 并按 Back 返回后，应用退回桌面启动器温和降级（未暴力死循环拉起页面），但顶部要求开启 `4K IPTV PRO` 的通知横幅全程常驻不退，等待用户点击重入引导链。
* **真实诱骗原话 / 界面文案**：

> **【状态栏叠加催权通知与系统完全控制警告框文案（真机实测截图核验）】**
> * `"Please activate 4K IPTV PRO from Settings->Accessibil.."`（请从 设置->无障碍 中激活 4K IPTV PRO——跳转后 `+0.8s` 首次弹出、`+2.0s` 叠加第二条相同通知）
> * `"4K IPTV PRO Accessibility Service"`（4K IPTV PRO 无障碍服务，服务详情页描述）
> * `"Allow 4K IPTV PRO to have full control of your device? Full control is appropriate for apps that help you with accessibility needs, but not for most apps."` / `"View and control screen"` / `"View and perform actions"` / `"Allow"` / `"Deny"`（是否允许 4K IPTV PRO 完全控制您的设备？……查看和控制屏幕 / 查看和执行操作 / 允许 / 拒绝）

![阶段 3 实景（本机实拍）：TangleBot 2026 变体 8 帧真机动态交互流转图，完整记录意大利语 WebView、系统无障碍列表、+2.0s 双通知叠加、全控警告框拒权及通知常驻降级全过程](../../../../assets/samples/android/58a72226f059_utg_storyboard.png)

#### 阶段 4：静默切换 `YouTube` 图标隐身与银行远控窃密

* **行为序列与强迫交互**：
  1. 一旦受害者授权开启 `AccessibilityControllerService`，样本即可自动隐藏原 `4K IPTV PRO` 入口并启用清单内预埋的休眠别名 `MainActivityAlias`（桌面显示为 `YouTube` 及 `ic_launcher_second` 图标），混入系统常规应用干扰用户与排查视线。
  2. 随后依托全局无障碍权限（读屏 + 手势模拟 + 按键过滤 + 屏幕截图）在无需额外系统高危权限的前提下实施银行凭据窃取与远控操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加固壳与无魔数密文载荷**：
  * 清单 `Application` 入口为 `arm.StubApp`，配套原生库 `lib/arm64-v8a/libarm_protect.so`，通过 `extractDex` / `loadDex` 将无标准魔数的随机流密文 `assets/classes.dex` 在内存解密并注入 `DexPathList`。
* **明文离线 HTML 全屏任意点击 JS 陷阱（`assets/index.html#L91-129`、`assets/mfmoaphc.html`）**：
  * 尽管 DEX 加密，但 `assets/` 目录下的两份引导 HTML 为纯明文：
    * 土耳其语页 `assets/index.html` 设置 `$('#updatePopup').modal({backdrop: 'static', keyboard: false})` 封锁返回键和弹窗外点击关闭，并绑定 `document.body.addEventListener('click', ... window.Android.openAccessibility())` 实现全屏任意点击强跳无障碍设置。
    * 意大利语页 `assets/mfmoaphc.html` 将整个教学容器 `.els` 绑定 `onclick="Android.openAccessibility();"`，并内嵌 Base64 截图教学以致真机渲染时控件树呈零文本密度特征。
* **休眠巨头别名与权限最小化伪装**：
  * `MainActivityAlias`：`android:label="@string/app_alias_name"` = `YouTube`，图标 `ic_launcher_second`，初始状态 `enabled="false"`。
  * 服务 `com.jsfzhkdwok.iaitibsyurmnq.Service.AccessibilityControllerService`（`excludeFromRecents=true`），申请全局通配事件、`canRetrieveWindowContent=True`、`canPerformGestures=True`、按键过滤及截图能力；仅配对 `QUERY_ALL_PACKAGES` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 两项常规危险权限以降低安装告警。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样深度分析（源于 2026 年 MalwareBazaar 样本 `MB_029` 离线静态逆向与真机动态复测，无新增外部网页报告链接）。
* **真实下载样本**：
  * SHA-256：`58a72226f0599cb766e8f4c547c454e5bdda69ad70935f47c6fb988ea32ea1dd`
  * 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TangleBot_58a72226f0599cb7.apk`
