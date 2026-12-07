# [事件] Medusa V3、BingoMod、CraxsRAT 与 SpyNote 远控木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 欧美、东南亚（马来西亚等）及全球（Android）
* **涉事软件与样本**：Medusa V3（轻量化变体）、BingoMod、CraxsRAT（`775f7b2ce1861a3ef59f002ccaff76f5e864e2a7125d935281847e5fbf6b5c0b`、`cf4e485ae895d0d65d2d4f051fb8cd577c7be162e53e178e1413e5682fd31a5f`）、SpyNote（`94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过钓鱼短信（Smishing）、仿冒应用商店页、社交平台客服或假冒杀毒/清洁服务广告诱导下载侧载 APK（BingoMod 常伪装为安全查杀工具如 AVG/McAfee 仿冒品；CraxsRAT 在马来西亚常伪装为家政/宠物/购物 App）。 | **【伪装系统或应用更新 / 安全查杀】**<br>「New system software is available, Tap to learn more」 |
| **2. 诱导进入/下载** | 引导用户允许浏览器「安装未知来源应用」完成侧载安装；部分 CraxsRAT 与 SpyNote 变体利用图标隐藏或伪装系统设置图标降低卸载意愿。 | — |
| **3. 端内强迫交互** | 冷启动后立即阻断正常页面流转，反复弹出系统无障碍服务（Accessibility Service）请求页，诱导授予无障碍及设备管理器/悬浮窗权限；授权后木马自动静默点击同意短信、通话记录、录屏（MediaProjection）等其余敏感权限。 | **【安全防护核验 / 系统更新阻断】**<br>以「需开启无障碍权限以启动安全扫描/完成系统软件更新」为由强制引导授权。 |
| **4. 盗刷/收割** | • **设备端实时 VNC 控屏（ODF）**：通过无障碍节点遍历与实时屏幕流，攻击者在受害者手机黑屏或假更新遮罩下直接发起网银转账；<br>• **反取证自毁擦除**：BingoMod 在完成银行资金转移后，调用设备管理器权限强制恢复出厂设置（Factory Reset）以销毁本地证据。 | — |







### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202611_SpyNote_WeChatMasquerade_99Perm_ClassGen12A11y_PackedDEX_2138f6e7|Android 2026-11 SpyNote 仿冒微信包名 com.tencent.mm（99 项极限权限 + ClassGen12 无障碍服务 + 加密加壳零明文 DEX 实样）]]（`2026-11-19` | `Android` | `2138f6e7b164`）
- [[samples/[sample] Android_LiveNetTV_13Perm_A11y_DynamicDex_SessionDropper_e6e736df|Android 仿免费直播软件 LiveNetTV（13 权限无障碍 + 动态 DEX + PackageInstaller Session 投放实样）]]（`e6e736df1923`，`Android`，永久落盘验证）
- [[samples/[sample] Android_PlayGamesExtension_7Perm_ZeroA11y_7DEX_202504_3055fc20|Android 2025-04 仿谷歌游戏组件 Play Games Extension（仅 7 权限零无障碍却藏 7 项高危 DEX 原语实样）]]（`3055fc207f21`，`Android`，永久落盘验证）
- [[samples/[sample] Android_AndroRAT_202504_MyGallery_ZeroA11y_MediaProjection_Notif_d6270518|Android 2025-04 AndroRAT 仿相册应用 My Gallery（25 权限零无障碍 + 通知监听 + 录屏/虚拟显示实样）]]（`d62705186c48`，`Android`，永久落盘验证）
- [[samples/[sample] Android_AndroRAT_202611_GoogleServiceFramework_ZeroA11y_MediaProjection_e5d144f8|Android 2026-11 AndroRAT 仿 Google Service Framework（零无障碍 16 权限 + 录屏/虚拟显示/无障碍覆盖 6 原语实样）]]（`e5d144f829df`，`Android`，永久落盘验证）
- [[samples/[sample] Android_SpyNote_DiscordPTB_TripleCrown_A11y_Admin_VPN_202611_1ca2a4da|Android 2026-11 SpyNote 仿 DiscordPTB（无障碍+设备管理+VPN 三冠王 + 14 项 DEX 原语实样）]]（`1ca2a4da6bc6`，`Android`，永久落盘验证）
- [[samples/[sample] Android_AndroRAT_2026Nov_GoogleServiceFramework_ZeroA11y_9fed0201|[sample] Android_AndroRAT_2026Nov_GoogleServiceFramework_ZeroA11y_9fed0201（2026-11-18 AndroRAT伪Google Service Framework实样：免无障碍清单却内置录屏/虚拟屏/锁屏全套DEX原语）]]（`sha256:9fed0201321e` · 本地实样已落盘）
- [[samples/[sample] Android_GoogleInstaller_2026Nov_ZeroA11y_UnsignedCert_e01da32b|[sample] Android_GoogleInstaller_2026Nov_ZeroA11y_UnsignedCert_e01da32b（2026-11-17 仿Google Service免无障碍侧载木马com.google.installer：无V1证书+39项通话录音与装包权限）]]（`sha256:e01da32b9a20` · 本地实样已落盘）
- [[samples/[sample] Android_SpyNote_BareJumpZeroUI_AndroidLabel_0f0f86e0|[sample] Android_SpyNote_BareJumpZeroUI_AndroidLabel_0f0f86e0（SpyNote零文案裸跳实样Android：冷启动即finish闪退直甩无障碍设置+无标签无描述裸服务伪装系统提示）]]（`sha256:0f0f86e025dd` · 本地实样已落盘）
- [[samples/[sample] Android_Hawkshaw_SystemSettings_OnActivityResultOEMAutoStart_cb1cbb2c|[sample] Android_Hawkshaw_SystemSettings_OnActivityResultOEMAutoStart_cb1cbb2c（Hawkshaw仿System Settings：onActivityResult五连环回调含厂商自启动页+零描述无障碍键录+获权隐标）]]（`sha256:cb1cbb2cadb2` · 本地实样已落盘）
- [[samples/[sample] Android_Hawkshaw_IdeaSecurity_NICFSCert_6PermSerialChain_fa7fcbf0|[sample] Android_Hawkshaw_IdeaSecurity_NICFSCert_6PermSerialChain_fa7fcbf0（Hawkshaw远控Idea Security：6大高危权限串行逼权链+不可取消循环弹窗+获权瞬间GLOBAL_ACTION_BACK关设置页）]]（`sha256:fa7fcbf01a25` · 本地实样已落盘）
- [[samples/[sample] Android_SpyNote_2026Nov_WeChatPkgBlankLabel_800870d6|[sample] Android_SpyNote_2026Nov_WeChatPkgBlankLabel_800870d6（2026-11-19 SpyNote仿冒微信官方包名com.tencent.mm：空白应用名+99项全量高危权限+印度地下证书）]]（`sha256:800870d67632` · 本地实样已落盘）
- [[samples/[sample] Android_SpyNote_SyriaTelGP11111_4da62e68|[sample] Android_SpyNote_SyriaTelGP11111_4da62e68（SpyNote中东电信马甲com.syria.tel/Android：无证书+gp=11111全开位掩码+零说明死循环直跳无障碍）]]（`sha256:4da62e68027d` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_SpyNote_2026TG88_MIUIScreenshot_34670aa2|[sample] Android_SpyNote_2026TG88_MIUIScreenshot_34670aa2（2026 SpyNote TG88：高仿MIUI全屏截图教学+裸URL充当无障碍描述+单空格隐藏引导Activity）]]（`sha256:34670aa23c3e` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_SpyNote_2026ZeroMetaEmbeddedAPK_f3fe3470|[sample] Android_SpyNote_2026ZeroMetaEmbeddedAPK_f3fe3470（2026 SpyNote零元数据无障碍远控：透明入口onResume死循环直跳+获权静默投放内嵌二阶段APK）]]（`sha256:f3fe34702fef` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_SpyNote_2026BlockchainExtraComp_3dc24332|[sample] Android_SpyNote_2026BlockchainExtraComp_3dc24332（2026 SpyNote假Blockchain：反模拟器+EXTRA_COMPONENT_NAME直达开关+透明空格别名+省略号描述）]]（`sha256:3dc24332f897` · 本地APK与审计目录已落盘）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `AhMyth` / `ahmyth.mine.king.ahmyth` | `881668984b395f28...` | 高危权限: `CAMERA`, `FOREGROUND_SERVICE`, `READ_CONTACTS`, `READ_SMS`, `RECORD_AUDIO` | [查看完整逆向](./samples/%5Bsample%5D%20AhMyth_ahmyth.mine.king.ahmyth_88166898.md) |
| `CraxsRAT` / `com.uisy.cache.installertest` | `5f94e59c132a7ed0...` | 高危权限: `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20CraxsRAT_com.uisy.cache.installertest_5f94e59c.md) |
| `DogeRAT` / `willi.fiend` | `5df2b81fbb3c4412...` | 高危权限: `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20DogeRAT_willi.fiend_5df2b81f.md) |
| `SpyNote` / `com.tencent.mm` | `19cbb79dabd98b89...` | 高危权限: `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `NFC`, `PROCESS_OUTGOING_CALLS` | [查看完整逆向](./samples/%5Bsample%5D%20SpyNote_com.tencent.mm_19cbb79d.md) |
| `SpyNote` / `com.tencent.mm` | `28ffffe619b6ad1f...` | 高危权限: `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `READ_CONTACTS`, `READ_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20SpyNote_com.tencent.mm_28ffffe6.md) |
| `SpyNote` / `com.tencent.mm` | `a5839c587d77a4be...` | 高危权限: `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `NFC`, `PROCESS_OUTGOING_CALLS` | [查看完整逆向](./samples/%5Bsample%5D%20SpyNote_com.tencent.mm_a5839c58.md) |
| `SpyNote` / `com.tencent.mm` | `e3f34ef496279c2f...` | 高危权限: `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `READ_CONTACTS`, `READ_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20SpyNote_com.tencent.mm_e3f34ef4.md) |
| `SpyNote` / `produces.amber.ultra` | `94a3b1fc83032323...` | 高危权限: `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `READ_CONTACTS`, `READ_SMS` | [查看完整逆向](./samples/%5Bsample%5D%20SpyNote_produces.amber.ultra_94a3b1fc.md) |

| `CraxsRAT` / `com.veloxapp.speedcore` | `fc9960917291f0a6...` | 伪装 `Safe Russia`（`targetSdk=35`）+ 无障碍 + 通知监听 `Notification Reader` + 无线调试 ADB 6 位配对码捕获 + 零亮度黑屏与虚拟屏 | [查看完整逆向](./samples/%5Bsample%5D%20CraxsRAT_com.veloxapp.speedcore_fc996091.md) |
### 汇聚信源与样本
* [Cleafy: Medusa Reborn — A New Compact Variant Discovered (2024)](https://www.cleafy.com/cleafy-labs/medusa-reborn-a-new-compact-variant-discovered)
* [Cleafy: BingoMod — The New Android RAT That Steals Money and Wipes Data (2024)](https://www.cleafy.com/cleafy-labs/bingomod-the-new-android-rat-that-steals-money-and-wipes-data)
* [Group-IB: CraxsRAT Targeting Users in Malaysia (2024)](https://www.group-ib.com/blog/craxs-rat-malaysia/)
* [CYFIRMA: SpyNote — Unmasking a Sophisticated Android Malware (2024)](https://www.cyfirma.com/research/spynote-unmasking-a-sophisticated-android-malware/)
- [`[sample] SpyNote_com.tencent.mm_cedb29b3.md`](./samples/%5Bsample%5D%20SpyNote_com.tencent.mm_cedb29b3.md) — 2026-11 实测样本（盗用微信官方包名 `com.tencent.mm` + 完全空白应用名 `""` 视觉隐身 + 99 项全量厨房水槽式权限含后台剪贴板读取/无障碍/音量长按监听 + 非官方 `CN=astra` 印度自签证书）
- [`[sample] SpyMax_Credito_build.ledear.ryeuy_ec856bb2.md`](./samples/%5Bsample%5D%20SpyMax_Credito_build.ledear.ryeuy_ec856bb2.md) — 2025-03 实测高配样本（15 项 DEX API + 同时申请**华为 `USE_COMPONENT` + OPPO + OPLUS** 三项国产 OEM 权限 + 无障碍 `canTakeScreenshot` + 设备管理 `wipe-data` + `VpnService` 防火墙 + 巴西 Caixa 银行 + 词表投毒 `GRESSTR`）
- [SpyNote (`com.tencent.mm` / `61f9d847`) — 2026-11 盗用微信包名+空白应用名+99项全量权限变体实测逆向](samples/[sample]%20SpyNote_com.tencent.mm_blank_61f9d847.md)
- [[[sample] SpyNote_WeChatBlank_cdc1ac84]] — 2026-11-19 捕获的 SpyNote/CraxsRAT 样本，直接劫持微信官方包名 `com.tencent.mm` 但采用垃圾自签证书（`CN=Hello, C=MG`），刻意置空应用展示名 `` 实现无标题隐身，压低 `targetSdk=28` 并一次性索取 99 项权限及混淆无障碍类 `genoms.filter.mega.ClassGen12`。
- [[[sample] SpyNote_BlockchainFakeSettings_118f0bba]] — 2026 年真机 UTG 实测 SpyNote/Craxs 样本（`Blockchain`），后台 1 秒轮询 + 全屏通知死循环拉起高仿系统无障碍设置页（配伪开关与伪返回箭头），将多数 Activity 标签置为单空格、无障碍描述仅填 `'...'`，页面内任意点击均直跳目标无障碍组件开关。
- [[[sample] SpyNote_DEL0x7F_ControlChar_129ee4f3]] — 2026 年真机 UTG 实测高对抗 SpyNote 样本（`com.duke.centers`），在桌面名与无障碍服务名首字节注入不可见 ASCII 控制符 `DEL (0x7F)`（`\x7fnered`）致系统列表与授权框渲染异常，同时自绘假系统 `Accessibility Service` 顶栏配 GIF 教学与拒权死循环。
- [[[sample] SpyNote_SystemInfoTranslucent_1495da4f]] — 2026 年真机 UTG 实测 SpyNote 样本（`cmf0.c3b5bm90zq.patch`，桌面俄语 `олях`），采用 `Theme.Translucent.NoTitleBar` 全透明无界面启动，凭开关位 `gp="11111"` 在冷启动与每次 `onResume` 静默直跳无障碍列表诱开伪系统包名 `systeminformation.android.app`，获权即自藏图标。
- [[[sample] SpyNote_OfficeSuiteHeadless_468ad8a7]] — 真机 UTG 实测 SpyNote 样本（`com.android.tester`），冒充知名办公套件 `OfficeSuite`，以 `Theme.Translucent.NoTitleBar + excludeFromRecents` 实现“点开无界面”直接把用户丢进系统无障碍页并死循环重跳，连 `accessibilityservice` meta-data 与描述都刻意省略，获权后自藏图标投放二阶段。
- [[[sample] SpyNote_SecurityCheckerEventAll_56514c25]] — 真机 UTG 实测 SpyNote 样本（`cmf0.c3b5bm90zq.patch`，桌面 `Security Checker`，服务名仅一词 `Security`），无任何引导说明即借透明无界面入口在 `onResume` 死循环强拉无障碍设置页，获权后动态设置 `eventTypes=-1` 全量监听并窃取所有前台屏幕内容。
- [[[sample] SpyNote_SystemAndroidGP11111_8cc9ceae]] — 真机 UTG 实测 SpyNote 极简对抗对照样本（`cmf0.c3b5bm90zq.patch`，`System Android`）：无空白换行、无同形字、无多别名、无伪造遮罩，仅凭混淆类 `C1~C15` + 透明 Activity + 开关 `gp="11111"` 无限重跳系统设置页逼开冒名为 `System Android` 的无描述服务。
- [[[sample] SpyNote_ESETPackageKeylogger_75554364]] — 真机 UTG 实测 SpyNote 样本，公然盗用知名安全厂商 ESET 移动杀毒官方包名 `com.eset.ems2.gp` 而将桌面与无障碍服务伪装为无害工具 `Any Number`，无布局透明入口先弹设备管理器再无条件直跳无障碍页，获权后立即开启全量击键与文本回传。
- [[[sample] SpyNote_BlockchainBlankEagle_02944967]] — 2026 年 Pool-02 实测 SpyNote 样本（`com.fees.claim`，`Blockchain`），内置 Play Store 与 Binance/Blockchain 多重伪装页，无障碍服务名留空、描述仅 `'...'`、`settingsActivity` 指向无效的 `com.eagle.*` 包前缀，并借 15/25 轮询配全屏通知持续强拉高仿设置页。
