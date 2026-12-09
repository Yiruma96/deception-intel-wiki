# [事件] MoqHao 物流短信木马弹出虚假防垃圾短信提示诱导设为默认短信应用拦截验证码案

* **攻击类型**：高危权限诱导 · 物流快递短信钓鱼（Smishing）+ 短链接跳转投递 + Unicode 混淆仿冒应用名 + 安装后免点击自动启动 + 虚假“防垃圾短信”话术诱导切换默认短信应用（`ROLE_SMS`）拦截金融验证码
* **活跃时间与地区**：2015 年首次发现，2024-02-07 McAfee 披露免交互自启动及默认短信诱导新变种，本地最新实样捕获于 2026-04-15 · 传统主要针对日本与韩国，新变种多语言文本已扩展覆盖法国、德国与印度 · 原文及样本档案未披露具体受害人数与涉案金额定量指标
* **涉事软件与样本**：
  * **威胁团伙与家族**：`Roaming Mantis` 团伙 / `MoqHao` 家族（McAfee 检测名 `Android/MoqHao`）
  * **2024 年 McAfee 披露变种样本（均以特殊 Unicode 粗体字伪装 Chrome 图标与名称，配合随机包名）**：
    * 包名 `gb.pi.xcxr.xd`，显示名 `ch𝒓om𝒆`，SHA-256 `2576a166d3b18eafc2e35a7de3e5549419d10ce62e0eeb24bad5a1daaa257528`
    * 包名 `malmkb.zdbd.ivakf.lrhrgf`，显示名 `ch𝒓𝒐me`，SHA-256 `61b4cca67762a4cf31209056ea17b6fb212e175ca330015d804122ee6481688e`
    * 包名 `vfqhqd.msk.xux.njs`，显示名 `ch𝒓𝒐me`，SHA-256 `b044804cf731cd7dd79000b7c6abce7b642402b275c1eb25712607fc1e5e3d2b`
    * 包名 `hohoj.vlcwu.lm.ext`，显示名 `chro𝒎𝒆`，SHA-256 `bf102125a6fca5e96aed855b45bbed9aa0bc964198ce207f2e63a71487ad793a`
    * 包名 `enech.hg.rrfy.wrlpp`，显示名 `𝒄hro𝒎e`，SHA-256 `e72f46f15e50ce7cee5c4c0c5a5277e8be4bb3dd23d08ea79e1deacb8f004136`
    * 包名 `gqjoyp.cixq.zbh.llr`，显示名 `chr𝒐𝒎e`，SHA-256 `f6323f8d8cfa4b5053c65f8c1862a8e6844b35b260f61735b3cf8d19990fef42`
  * **本地归档 2026 年实样（`Sagawa-H` 日本佐川快递主题）**：原始文件 `sagawa.apk`（`3,016,263` 字节），包名 `uo4ly9a4bo.lab58y_dks.h16n0i8vl1gg`，桌面显示名 `Sagawa-H`（`targetSdk=36` / Android 16，签名证书仅含孤立单字段 `Country: AR`，零无障碍服务声明，声明 18–19 项权限含 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_PHONE_STATE`、`POST_NOTIFICATIONS`、`DUMP`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 等），SHA-256 `238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/MoqHao_238eeea51b2d_238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MoqHao_238eeea51b2d53ff.apk`
  * **配置拉取平台**：合法图床社交平台 `Pinterest` 个人主页（用于动态托管与更新多语言钓鱼消息与 URL）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒物流快递钓鱼短信与短链接跳转投递

* **行为序列与强迫交互**：
  1. Roaming Mantis 团伙向目标地区手机用户群发仿冒快递配送通知的钓鱼短信（Smishing），内嵌合法短链接服务生成的跳转 URL（规避安全网关直接封锁自有恶意域名）。
  2. 受害者点击短链接后被重定向至恶意落地页，下载使用 Chrome 图标与 Unicode 粗体变形名称（如 `ch𝒓om𝒆`）或快递品牌名（如 `Sagawa-H`）伪装的 MoqHao 安装包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 团伙群发冒充快递物流公司包裹派送通知的钓鱼短信，并利用合法短链接服务掩护恶意下载页诱导点击下载 APK。

#### 阶段 2：安装即免点击自动启动执行

* **行为序列与强迫交互**：
  1. 传统 MoqHao 需诱骗受害者手动点击桌面图标启动应用；而 McAfee 披露的新变种滥用 Android 系统特性（当应用内特定属性值设为唯一时，系统在应用安装完成后即自动运行校验代码），在安装落地的瞬间无需任何用户点击交互即自动触发恶意初始化进程。
  2. 同时，木马在应用名称中混入特殊 Unicode 粗体字符使视觉呈现仍为“Chrome”，但规避基于 `应用名 (Chrome)` 与 `真实包名 (com.android.chrome)` 一致性的简单规则比对。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前置虚假“防垃圾短信”弹窗诱导切换默认短信应用

* **行为序列与强迫交互**：
  1. 应用自动运行后，在拉起系统「设置为默认短信应用（Default SMS App）」授权设置弹窗之前，先向受害者展示一条多语言前置虚假说明消息，谎称必须配置该应用以防止垃圾短信骚扰。
  2. 紧接着系统弹出默认短信应用选择框，受害者受前述防骚扰保护话术误导点击确认，将该恶意软件设为设备默认短信客户端。
  3. 在本地归档的 2026 年 Android 16 实样 `Sagawa-H`（`238eeea51b2d`）中，应用同样刻意不声明无障碍服务，而是冷启动后直接触发系统电话管理与短信类运行时敏感权限弹窗。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（McAfee 报告）】**
> * 在系统默认短信应用设置窗弹出之前，显示一条虚假提示信息，告知用户必须设置该应用以「防止垃圾短信（prevent spam）」，且内置了适配日本、韩国、法国、德国与印度的多语言诱导文案。
>
> **【本样本真机实采系统权限弹窗文案（`Sagawa-H` / `238eeea51b2d`）】**
> * `"Allow Sagawa-H to make and manage phone calls?"`（允许 Sagawa-H 拨打和管理电话吗？）
> * 按钮选项：`"Allow"` / `"Deny"`

![阶段 3 实景（本机实拍 · `MoqHao` `Sagawa-H` `238eeea51b2d`）：在模拟机中直接弹出系统敏感权限弹窗“Allow Sagawa-H to make and manage phone calls?”诱导授权](../../../../assets/samples/android/238eeea51b2d_emu_step1.png)

#### 阶段 4：短信拦截、Pinterest 运营商定制通知与 WebSocket 远控窃密

* **行为序列与强迫交互**：
  1. 成为默认短信应用或获取短信权限后，MoqHao 初始化阶段建立通知渠道，检测设备所属移动运营商，并从攻击者维护的 Pinterest 个人主页配置中拉取对应语言/运营商的钓鱼通知文本与 URL（若远端字符串为空，则回退使用硬编码在代码中的各运营商钓鱼消息模板），向用户推送虚假运营商通知诱骗二次点击。
  2. 木马通过 WebSocket 连接 C2 服务器，支持 20 项远控指令持续收割受害者资产：全量窃取短信与银行 OTP 验证码（`getSmsKW`）、向外发送欺诈/扩散短信（`sendSms`）、窃取韩国公认认证书（`getnpki`）、窃取通讯录（`gcont`）与全机照片（`get_photo`）、获取 IMEI/SIM/Android ID（`getPhoneState`）、静默拨号（`call`）、切换静音/振动掩盖来电短信提示（`setRingerMode` / `setRecEnable`）、模拟返回桌面（`showHome`）以及查询已装应用与银行 App（`get_apps` / `hasPkg`）。
* **真实诱骗原话 / 界面文案**：原文未披露通知推送内具体文字原句（仅确认按设备运营商从 Pinterest 拉取或回退内置钓鱼文案）。

---

### 真实样本静态逆向与代码对抗特征

* **McAfee 披露的 2024 变种核心机制与 C2 指令集**：
  * **Unicode 应用名对抗**：在 `Chrome` 字符中交错使用 Unicode 粗体/斜体变体字符（如 `ch𝒓om𝒆`、`chro𝒎𝒆`），搭配随机 3–4 段包名（如 `gb.pi.xcxr.xd`、`malmkb.zdbd.ivakf.lrhrgf`）。
  * **WebSocket C2 指令表（20 项）**：`getSmsKW`（上传全部短信）、`sendSms`（发送短信）、`setWifi`（开关 Wi-Fi）、`gcont`（上传通讯录）、`lock`（写入 SharedPreferences `"lock"` 键值）、`bc`（检查 SIM 状态）、`setForward`/`getForward`（读写 `"fs"` 转发键值）、`hasPkg`（检测特定包是否安装）、`setRingerMode`/`setRecEnable`（按 SDK 版本设置静音或振动模式）、`reqState`（上报网络/电量/MAC/权限状态）、`showHome`（模拟 Home 键返回桌面）、`getnpki`（窃取韩国公认认证书 NPKI）、`http`（发起 HTTP 请求）、`call`（静音模式下拨打指定号码）、`get_apps`（获取已安装应用列表）、`ping`（心跳检测）、`getPhoneState`（读取 IMEI/SIM 卡号/Android ID/序列号）、`get_photo`（窃取全部照片）。
* **本地归档 2026 实样（`Sagawa-H` / `238eeea51b2d`）字节取证特征**：
  * **极简 DEX + 原生库架构**：APK 体积 `3,016,263` 字节，仅含 1 个极简 `classes.dex`（`6,072` 字节），核心逻辑下沉至 `lib/arm64-v8a/libzln.so`。
  * **Android 16 零无障碍权限配置**：`targetSdk=36`，`AndroidManifest.xml` 零 `AccessibilityService` 声明，集中申报 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_PHONE_STATE`、`POST_NOTIFICATIONS`、`DUMP`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 等 18–19 项权限，签名证书仅包含孤立单字段 `Country: AR`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MoqHao evolution: New variants start automatically right after installation | McAfee Blog](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/moqhao-evolution-new-variants-start-automatically-right-after-installation)
* **真实下载样本**：
  * 样本标识：`MoqHao`（`Sagawa-H` / `uo4ly9a4bo.lab58y_dks.h16n0i8vl1gg`）
  * 完整 SHA-256：`238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/MoqHao_238eeea51b2d_238eeea51b2d53ff08b3129fe6d6be75a13c12090e4063a1455fad614054d4b3.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MoqHao_238eeea51b2d53ff.apk`（关联仓库样本档案：`wiki/[高危权限诱导] Permission Inducement/samples/[sample] Android_MoqHao_2026Apr_SagawaH_SDK36_ZeroA11ySMS_238eeea5.md`）
