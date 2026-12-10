# [事件] BeatBanker克隆Play商店诱装巴西社保退税应用循环播放极低音量音频防杀并覆盖钱包盗币案

* **攻击类型**：高危权限诱导 · 1:1 克隆 Google Play 商店仿冒巴西社保/StarLink 应用侧载 + 静默音频流媒体保活 + 门罗币挖矿与 USDT 钱包覆盖层掉包盗币（后期演进投放 BTMOB 远控）
* **活跃时间与地区**：2025 年 7 月 26 日（BTMOB 运营者 `brmobrats` 在 GitHub 公开截图与站点 `btmob[.]xyz`）→ 2026 年 3 月（Kaspersky GReAT 披露活跃于巴西的双栖安卓木马战役 BeatBanker 及其最新通过 WhatsApp 与钓鱼站分发、改投 BTMOB RAT 的 StarLink 变体）。主要波及巴西移动互联网用户，借助巴西国家社会保障局（Instituto Nacional do Seguro Social，INSS）提供 90 余项社保与退税服务的公信力实施精准诱骗。
* **涉事软件与样本**：
  * **恶意家族**：BeatBanker（卡巴斯基启发式判定 `HEUR:Trojan-Dropper.AndroidOS.BeatBanker` / `HEUR:Trojan-Dropper.AndroidOS.Banker`）；挖矿组件为 ARM 编译版 `XMRig 6.17.0`（解密后重命名为 `d-miner`）；后期远控载荷为 `BTMOB RAT`（衍生自 CraxsRAT、CypherRAT 与 SpySolr 的 MaaS 家族）。
  * **伪装应用与包名**：一阶段诱饵 `INSS Reembolso`（`INSS_Reembolso_v5.0`，包名 `com.tkdzo.tfvpl`，内含加载器类 `com.example.vitusscanbypassbootstrapper.DexLoader`）及最新变体 `StarLink`；二阶段释放的银行木马 `INSS Reebolso`（包名 `com.destination.cosmetics`）。
  * **钓鱼域名与 C2 基础设施**：
    * 高仿 Google Play 钓鱼站点：`cupomgratisfood[.]shop`
    * 矿机与载荷分发域名：`fud2026[.]com`、`accessor.fud2026[.]com`（下发 `libmine-<arch>.so`）、`pool.fud2026[.]com:9000`、`pool-proxy.fud2026[.]com:9000`、`aptabase.fud2026[.]com`、`aptabase.khwdji319[.]xyz`
    * 隐蔽控制与环境探测：滥用 Google Firebase Cloud Messaging（FCM）作为主 C2 遥测/指令信道，调用 `https://ipapi.is` 检测移动网络与 VPN 状态；BTMOB 关联域名 `btmob[.]xyz`、`bt-mob[.]net`。
  * **样本哈希（MD5）**：`F6C979198809E13859196B135D21E79B`（`INSS Reebolso`）、`D3005BF1D52B40B0B72B3C3B1773336B`（`StarLink` 变体）。
  * **高危权限与劫持目标**：`REQUEST_INSTALL_PACKAGES`（绕过 Play 商店侧载安装）、`AccessibilityService`（无障碍服务）、`TYPE_APPLICATION_OVERLAY`（悬浮覆盖与黑色 `FrameLayout` 锁屏遮罩）、`Device Administrator`（支持锁屏 `adm<>lck<>` 与擦除恢复出厂 `adm<>wip<>`）、忽略电池优化（Doze/App Standby）、自定义虚拟键盘、VPN 防火墙（`FW<*>`）；重点监控 Binance（`com.binance.dev`）、Trust Wallet（`com.wallet.crypto.trustapp`）、Google Authenticator 及 Chrome/Firefox/sBrowser/Brave/Opera/DuckDuckGo/Dolphin/Edge 等 8 款浏览器。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：1:1 复刻 Google Play 商店页面诱装「INSS 社保退税」应用

* **行为序列与强迫交互**：
  1. 攻击者搭建外观与 Google Play 商店完全一致的钓鱼网页（如 `cupomgratisfood[.]shop`），页面内上架多个高仿应用，其中核心诱饵为冒充巴西国家社会保障局（INSS）官方移动门户的 `"INSS Reembolso"`（社保退税）应用（后期变体还利用 WhatsApp 消息与钓鱼站伪装 `"StarLink"` 分发）。
  2. 巴西公民在办理退休申请、体检预约、查询 CNIS 社会信息登记及税单/退税明细时误入该高仿页面，被引导直接下载并侧载安装名为 `INSS_Reembolso_v5.0`（包名 `com.tkdzo.tfvpl`）的恶意 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（高仿 Google Play 社保退税页）】**
> * 据 Kaspersky GReAT 披露，钓鱼站点 `cupomgratisfood[.]shop` 在视觉布局上 1:1 复刻 Google Play 商店界面，上架冒充巴西国家社会保障局（INSS）官方门户的 `"INSS Reembolso"` 应用，借民众办理退休、查询税务及退税状态的刚性需求诱导点击下载恶意 APK。

#### 阶段 2：伪造「应用更新」界⾯骗取装包权与无障碍权限

* **行为序列与强迫交互**：
  1. 恶意 APK 启动后先通过加壳原生库 `libludwwiuh.so` 解密释放 `l.so` 至 `/data/user/0/com.tkdzo.tfvpl/cache/`，再经 JNI 借助 `InMemoryDexClassLoader` 在内存中无文件加载核心 DEX（`com.example.vitusscanbypassbootstrapper.DexLoader`），并发起 `https://ipapi.is` 请求确认目标为真实移动设备而非分析环境。
  2. 通过环境检查后，木马再次在应用内渲染一个**高仿 Google Play 商店的应用详情页面**，声称 `"INSS Reembolso"` 有可用更新（Update available），以此强迫用户点击页面上的 `"UPDATE"`（更新）按钮。
  3. 受害者点击 `"UPDATE"` 后，木马借机索取 `REQUEST_INSTALL_PACKAGES`（允许安装未知应用）权限，从 `accessor.fud2026[.]com` 或 `fud2026[.]com` 拉取并解密隐藏的 `XMRig 6.17.0` 挖矿载荷（`d-miner`），同时直接安装二阶段银行木马 APK `"INSS Reebolso"`（包名 `com.destination.cosmetics`；在最新 StarLink 变体中则替换为直接投递全功能远控 `BTMOB RAT`）。
  4. 二阶段银行木马（或 BTMOB）随后将一条模拟「系统更新」的通知常驻固定在前台通知栏阻碍移除，并主动弹出请求引导受害者开启 `AccessibilityService`（无障碍服务）、`Draw Over Other Apps`（悬浮覆盖层）及电池优化白名单（`RPM<*>ACC`、`RPM<*>DRW`、`RPM<*>DOZ`），在 Android 13–15 系统中 BTMOB 甚至可在获取初始控制权后自动批复其余敏感权限。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Google Play 应用更新诱骗按钮文案】**
> * 应用名称：`"INSS Reembolso"` / `"INSS Reebolso"`
> * 引导操作按钮：`"UPDATE"`（直译：「更新」，实际用于触发 `REQUEST_INSTALL_PACKAGES` 授权并下载矿机及二阶段木马）

![阶段 2 实景（报告原图）：Kaspersky 披露的 BeatBanker 初始感染与两层原生 ELF 内存加载流（`cupomgratisfood[.]shop` → `INSS_Reembolso_v5.0` → `libludwwiuh.so` → `L.so / DexLoader`）](../../../../assets/report_screenshots/p1_perm/securelist-com-225baac093_f592dd26.png)

#### 阶段 3：后台无限循环播放极低音量音频骗取媒体活跃态防杀

* **行为序列与强迫交互**：
  1. 为应对现代 Android 系统严格的后台进程冻结与省电查杀机制，BeatBanker 的 `KeepAliveServiceMediaPlayback` 组件在启动前台常驻系统更新通知的同时，调用安卓原生 `MediaPlayer` 加载一段名为 `output8.mp3` 的 5 秒音频文件（报告指出该音频含少量中文语音且音量极低，人耳几乎不可闻）并设置无限循环播放。
  2. Android 操作系统由此将该恶意进程误判为「用户正在活跃收听的媒体播放前台服务」，从而豁免内存回收与省电强杀，使木马得以长期在后台静默驻留。
  3. 驻留期间，木马通过 Google Firebase Cloud Messaging（FCM）接收远端控制指令，并持续向攻击者上报 `isCharging`（是否充电）、`batteryLevel`（电量百分比）、`isRecentInstallation`（是否刚安装以延迟作恶规避检测）、`isUserAway`（屏幕熄灭且用户离开）、`overheat`（是否过热）与 `temp`（电池温度），据此动态启停门罗币挖矿进程（连接 `pool.fud2026[.]com:9000` 或代理 `pool-proxy.fud2026[.]com:9000`），避免因手机异常发烫、耗电过快暴露行踪。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面文案（核心持久化伪装手段为常驻「系统更新」通知搭配人耳不可闻循环音频流）。

#### 阶段 4：前台监听钱包转账并投射高仿覆盖页掉包 USDT 收款地址

* **行为序列与强迫交互**：
  1. 取得无障碍权限后，银行模块（`com.destination.cosmetics`）持续监测系统前台运行包名，重点锁定 **Binance（`com.binance.dev`）** 与 **Trust Wallet（`com.wallet.crypto.trustapp`）** 的 USDT 提现/转账流程，同时监控 Google Authenticator（`AccessService.SendGoogleAuth`）及 8 款手机浏览器访问的域名。
  2. 当受害者在 Binance 或 Trust Wallet 中发起 USDT 转账并进入交易确认界面时，木马瞬间使用 `WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY` 在真实界面上方铺设一段由 Base64 编码 HTML 渲染的高仿虚假覆盖页面（Binance 伪造页继续回显受害者自己复制的原收款地址，Trust Wallet 伪造页则显示正在加载图标拖延视线）。
  3. 在虚假覆盖层遮挡受害者视线的同时，木马读取原始提现地址与金额，并在底层调用 `AccessibilityNodeInfo.ACTION_SET_TEXT` 将真实交易界面中的收款地址悄然替换为攻击者经 C2 指令 `usdtress<*>` 预设的钱包地址并完成交易确认，令受害者在毫不知情中将 USDT 汇入攻击者账户。
  4. 此外，C2 指令集还支持调用 `BLKV<*>` 绘制全屏黑色 `FrameLayout` 遮罩屏蔽系统通知与操作痕迹、经无障碍自动点击宏（`Aclk<*>` / `sp<*>`）操控屏幕、通过 `srec<*>` 录制环境音频、窃取自定义键盘输入，或在最新 StarLink 变体中交由 `BTMOB RAT` 实现锁屏 PIN/图案捕获、双摄像头偷拍及全盘远程接管。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（加密钱包 USDT 转账覆盖层掉包）】**
> * 据 Kaspersky GReAT 披露，当受害者在 Binance 或 Trust Wallet 发起 USDT 提现时，木马在目标页面上方瞬时覆盖高度逼真的虚假 HTML 确认页：针对 Binance 用户显示其原先复制的收款地址以打消疑虑，针对 Trust Wallet 用户则展示加载中动画（loading icon），与此同时在后台通过 `ACTION_SET_TEXT` 将真实目标地址篡改为攻击者钱包地址。

---

### 真实样本静态逆向与代码对抗特征

* **双层 Native ELF 解壳与栈字符串（Stack Strings）对抗**：
  * 初始 APK 加载 `libludwwiuh.so`，由其解密释放第二层 ELF 文件 `l.so` 至 `/data/user/0/com.tkdzo.tfvpl/cache/`；`l.so` 避免直接显式调用敏感函数，而是采用栈字符串异或加密（XOR）在运行时还原 Java 方法名，并最终通过 `dalvik.system.InMemoryDexClassLoader` 在内存中加载核心 DEX（`com.example.vitusscanbypassbootstrapper.DexLoader`），避免 DEX 文件落地。
  * 若检测到模拟器/分析环境或 `CPU_ABI` 不匹配，立即调用 `android.os.Process.killProcess(android.os.Process.myPid())` 自毁退出；矿机载荷 `libmine-<arch>.so` 下载后使用 `CipherInputStream()` 解密，密钥派生自下载文件名的 SHA-1 哈希，解密后命名为 `d-miner` 并动态连接 `pool.fud2026[.]com:9000`（带 `--tls --nicehash -k` 参数）。
* **核心 C2 远程指令集与无障碍/覆盖层接口**：
```text
# 权限索取与屏幕覆盖遮罩指令
RPM<*>ACC / DOZ / DRW / INST : 分别请求无障碍、电池优化豁免(Doze)、悬浮窗与未知来源安装权限
BLKV<*>                      : 基于 WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY 绘制全屏黑色 FrameLayout 遮罩
usdtress<*>                  : 下发并设定触发钱包转账时用于掉包的 USDT 收款地址
goauth<*>                    : 打开 Google Authenticator 并开启 AccessService.SendGoogleAuth 窃取动态验证码
kill<*>                      : 置位 AccessService.bypass = True 并关闭 initializeService.uninstall 阻碍卸载
adm<>lck<> / adm<>wip<>      : 滥用 Device Administrator 立即锁屏或恢复出厂设置擦除数据
```
* **地址掉包与浏览器正则监控**：
  * 钱包覆盖页源码以 Base64 编码内置于银行模块中，地址替换直接依赖 `AccessibilityNodeInfo.ACTION_SET_TEXT`；浏览器 URL 抓取使用正则 `^(?:https?://)?(?:[^:/\\]+\\.)?([^:/\\]+\\.[^:/\\]+)`。
* **BTMOB 字符串还原机制**：最新投放 BTMOB 的变体对配置与敏感字符串采用循环短密钥逐字节异或（Repetitive XOR）加密，解密后转为 UTF-8 字符串解析控制配置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BeatBanker: Fake Play Store INSS App Looping Inaudible Audio for Persistence & Crypto Overlays - Securelist](https://securelist.com/beatbanker-miner-and-banker/119121)
