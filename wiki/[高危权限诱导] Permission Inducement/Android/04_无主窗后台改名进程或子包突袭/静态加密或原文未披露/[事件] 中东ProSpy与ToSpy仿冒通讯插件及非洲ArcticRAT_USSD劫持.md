# [事件] 中东ProSpy与ToSpy仿冒通讯插件及非洲ArcticRAT_USSD劫持

* **攻击类型**：高危权限诱导（仿冒通讯插件与浏览器/工具侧载、无障碍与本地无线 ADB 提权）、冒充执法与政务身份钓鱼（Smishing/Vishing）、运营商 USSD 指令劫持与 AI 辅助窃密
* **活跃时间与地区**：2024-09 至 2026-12 · 阿联酋（UAE）、罗马尼亚、尼日利亚、科威特、卡塔尔等中东、非洲及欧洲（EMEA）地区 · **定量指标**：
  * **EMEA 移动金融宏观态势**（Zimperium 2026-08）：30 个移动恶意家族活跃攻击 44 国逾 800 款银行与金融科技应用（其中阿联酋 38 款、科威特 15 款、卡塔尔 11 款、尼日利亚 8 款）。
  * **阿联酋假冒迪拜警方与 `UAE PASS` 活动**（Resecurity 2024-12）：2024 年 9–11 月检出逾 144 个主控域名及超 730 个仿冒“Dubai Police”变体域名，日均群发 5 万–10 万条钓鱼消息；阿联酋金融情报机构（UAEFIU）报告 2021–2023 年当地欺诈损失约 12 亿迪拉姆（3.26 亿美元）。
  * **`TZRat`（天泽远控）阿联酋/罗马尼亚活动**（ESET 2026-09 至 2026-12）：2026 年 9–10 月在阿联酋与罗马尼亚实网发现，关联 12 个管理后台面板，支持逾 100 条远控指令。
  * **`ArcticRAT` 演进活动**（Zimperium 2026-07 至 2026-11）：累计发现 78 个独立样本（42 个投放器、36 个载荷）、21 个 C2 IP（活跃分析 17 个，2/3 位于香港、20% 位于德国）与 129 条远控指令，2026 年 7 月起接入大模型自动提纯金融短信。
* **涉事软件与样本**：
  * **中东 `ProSpy` / `ToSpy`**：`ToSpy` 仿冒 `ToTok Pro`（`ae.totok.chat.apk`，SHA-256：`e18683bc061e888f158c9a3a7478615df2d7daae1952a072d7f549cd1c1e326a`）；`ProSpy` 仿冒 `Signal Encryption Plugin`；安装后将图标伪装为系统 `Play Services`。
  * **阿联酋迪拜警方 / `UAE PASS` 钓鱼套件（Smishing Triad）**：仿冒迪拜警方交通罚单与 `UAE PASS` 表单；域名含 `dubaipoit[.]com`、`dubaipoliauey[.]top`、`vcnjh[.]icu`、`traffic[.]itv[.]om` 及大量 `.icu`/`.site`/`.top` 域名；利用被盗阿尔巴尼亚企业邮箱与 Gmail（如 `dawnpricemdhxcidhv9359@gmail.com`）发送 iMessage/邮件。
  * **`TZRat`（`Android/Spy.TZRat.A`）**：仿冒 Chrome 浏览器（`chrome.apk` SHA-1 `043C2EDA6F91DCDAC7E1CD3CE38232E80B416194`、`file.apk` SHA-1 `782DAA66B0B57CB4D475D0409C1CDB35735E3C03`）；包名含 `tianzeadmin`，后台称「天泽远控 - 设备管理系统」；C2 含 `https://v3.p9a[.]xyz`、`v5.p9a[.]xyz`、`3z4[.]xyz`、`a2d[.]pw` 及 IP `188.114.97[.]9`、`38.22.89[.]117`（与 iOS `DarkSword` 面板存在同 IP 复用）。
  * **`ArcticRAT`**：包名含 `net.iceflow.arcticlink`、`net.frostlink.iceforge`（版本 `v6.3`–`v6.5.2`）；仿冒 Amazon、文件管理器、TikTok 及加密钱包应用；调用 xAI 接口（`grok-4.20-0309-non-reasoning`）；高危权限涉及无障碍服务、本地 `VpnService`、无线 ADB 调试、`MediaProjection`、通话/USSD（`call_snd`）及短信发送。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：政警恐吓、隐私插件诱饵与高仿商店引流

* **行为序列与强迫交互**：
  1. **中东政警与 `UAE PASS` 线（Smishing Triad）**：在阿联酋国庆假期（Eid Al Etihad）前后，攻击者先经 SMS、iMessage 或被劫持的企业邮箱发送仿冒迪拜警方（Dubai Police）的小额交通违章或驾照续期缴费通知，随即由呼叫中心冒充警官回拨恐吓，声称“全程录音调查”，威胁不配合将吊销驾照并扣押车辆。
  2. **中东通讯安全插件与浏览器线（`ProSpy` / `ToSpy` / `TZRat`）**：面向阿联酋注重隐私的移动用户，搭建高仿三星 Galaxy Store 或独立下载站推广所谓加密增强插件 `Signal Encryption Plugin` 与 `ToTok Pro`；`TZRat` 则伪装为 Chrome 浏览器在 Google Play 外传播。
  3. **多品牌工具与金融助手线（`ArcticRAT` 及 EMEA 银行木马）**：借助恶意广告、短信钓鱼、第三方论坛及 AWS 存储桶，利用高仿 Google Play 落地页冒充 Amazon、TikTok、文件管理器、加密钱包或本地金融支付工具诱导下载投放器。
* **真实诱骗原话 / 界面文案**：

> **【假冒迪拜警方“调查来电”逐字录音实录（Resecurity 披露）】**
> * `"We are calling you to check your records."`（“我们致电是为了核查您的记录。”）
> * `"You can check your mobile inbox, and our department at Dubai police will send you the investigation file number. Hope you have already received it from Dubai police."`（“您可以查看手机收件箱，我们迪拜警察局部门将向您发送调查档案编号。希望您已经收到迪拜警方发来的信息。”）
> * `"This is the investigation call, and this is the recorded line. Officers are listening to you on the call. I will ask you some investigation questions and you will answer correctly on the recorded line."`（“这是一通调查电话，且全程录音。警官正在通话中监听，我将向您提出调查问题，请在录音线路中如实作答。”）
> * `"First, can you tell me your legal occupation in our country?"`（“首先，请告诉我您在本国的合法职业是什么？”）
> * `"Who I am again, Captain Sheikh Abdul Aziz Ibrahimi."`（“再说一遍我是谁，我是谢赫·阿卜杜勒·阿齐兹·易卜拉希米上尉。”）
>
> **【原文转述话术（假警官胁迫与小额罚单诱饵）】**
> * 假冒督察警告受害人若不立即缴纳罚金，其驾驶证将被吊销且车辆将被扣押；配套短信以极低罚金金额降低戒心，诱使受害人在仿冒电子政务缴费页或假 `UAE PASS` 表单中提交银行卡与个人身份信息。

#### 阶段 2：外部侧载安装、空路由屏蔽与身份伪装

* **行为序列与强迫交互**：
  1. **凭证钓鱼跳转**：迪拜警方钓鱼受害人点击链接进入仿冒阿联酋电子政务缴费页或假 `UAE PASS` 核验界面；填写银行卡信息后，攻击者随即在钱骡控制的商户通道发起远超罚金的大额盗刷。
  2. **真假跳转与图标隐匿（`ProSpy` / `ToSpy`）**：用户侧载仿冒通讯插件后，恶意软件主动跳转拉起正版通讯应用以降低怀疑，并将自身桌面图标伪装成系统 `Play Services`。
  3. **双阶段投放与遥测致盲（`ArcticRAT`）**：投放器启动后以 WebView 伪造安装界面，先请求建立本地 `VpnService`（会话名 `VlockPJO`）将设备流量空路由以屏蔽 Google Play Protect 查杀遥测，随后从内部 `assets` 解密真实载荷并经 Android 会话安装器静默落盘，完成后关闭 VPN。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（`ArcticRAT` 投放器通过 WebView 展示仿冒 Amazon 等品牌安装进度页；`TZRat` 安装完设置后向罗马尼亚受害人展示硬编码的加密货币购买页 `coindisco[.]com` 掩护）。

#### 阶段 3：无障碍自批权、覆盖层遮蔽与本地无线 ADB 提权

* **行为序列与强迫交互**：
  1. **覆盖层遮挡下的多语种自动操控（`TZRat`）**：首次启动即弹窗引导开启无障碍服务；获权后立即铺设假 Chrome 加载页或假系统更新覆盖层遮蔽视线，依托内置 38 种语言设置词表（适配 12 种 Android 定制 UI）在后台自动连点“版本号”7 次开启开发者选项、打开无线调试并读取 6 位配对码，经本地回环与 `libspake2.so` 完成自我配对（已配对设备显示为 `tz-admin@android`）。
  2. **提权后的防撤权与防卸载回环（`TZRat` / `ArcticRAT`）**：借助本地 ADB 获得的 `shell`（UID 2000）权限，木马静默授予自身安全设置写入权（可自动重开被用户关闭的无障碍服务）、锁定 5555 端口维系持久调试通道，并启用设备管理器权限；当用户尝试撤销或卸载时，无障碍模块自动点击“返回”“取消”或触发 Home 键打断操作。
  3. **高仿锁屏与假勒索心理施压（`ArcticRAT`）**：向目标下发支持按地区实时替换标题文案的高仿锁屏界面（`<Phsing>`）截获 PIN、解锁图案或密码，并结合系统级校验确认凭据有效性；另内置无真实文件加密、仅循环滚动进度条的假勒索锁屏界面（`<Attack_run>`）实施恐吓敲诈。
* **真实诱骗原话 / 界面文案**：

> **【ArcticRAT 黑屏遮蔽界面文案（报告实景图标注原文）】**
> * `"Screen is locked"`（“屏幕已锁定”——实为亮度归零、不可关闭的全黑遮罩覆盖层，用于掩盖后台 HVNC 控屏与自批权操作）
>
> **【原文转述话术（TZRat / ArcticRAT 伪装覆盖层）】**
> * `TZRat` 在后台完成无障碍设置与无线调试配对时，前台展示假 Chrome 加载页、假系统更新进度或假“电量严重不足”提示；`ArcticRAT` 则通过远程下发本地化锁屏标题与假勒索加密进度界面诱导录入凭据或支付赎金。

#### 阶段 4：无感投屏接管、AI 短信提纯与运营商 USSD 静默划款

* **行为序列与强迫交互**：
  1. **中东聊天备份窃取与无标投屏接管（`ProSpy` / `ToSpy` / `TZRat`）**：`ToSpy` / `ProSpy` 在后台持续回传 `.ttkmbackup` 聊天备份与验证码；`TZRat` 借助 ADB `shell` 权限运行内置 `scrcpy` 实时串流屏幕，彻底绕过 `MediaProjection` 授权弹窗与状态栏录屏提示图标，配合 25 语种密码框识别与 `tz_keylog.db` 键盘记录实施静默网银接管。
  2. **AI 金融情报筛选与 HVNC 控屏（`ArcticRAT`）**：在全黑遮罩掩护下，通过独立端口启动无头虚拟显示 HVNC 与实时录屏窃密；并通过 `<xAI_API>` 指令将已安装应用列表与窃取短信送入外部大模型（`grok-4.20-0309-non-reasoning`），自动剔除垃圾广告、精准抽取银行/加密交易应用、一次性验证码、余额变动与转账通知，甚至自动评估受害人资产水平并汇总为结构化 JSON 回传。
  3. **运营商 USSD 静默执行与自毁**：针对依赖 USSD 代码办理移动支付与转账的地区生态，`ArcticRAT` 通过 `call_snd` 控制指令在后台静默拨号或执行运营商 USSD 业务/转账代码，并调用 `SmsManager` 无感外发短信；操作结束后可执行自卸载（`<apk_remove>`）或远程恢复出厂设置以清除取证痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`TZRat` 本地无线 ADB 自配对与无感 `scrcpy` 架构**：核心突破在于将通常跨终端的无线调试配对折叠至单机内部——利用无障碍读取屏幕 6 位配对码后，调用内置 `libspake2.so` 完成 SPAKE2 加密握手获取 `UID 2000` 权限，随后以 `shell` 身份拉起内置 `scrcpy` 经本地 Socket 转发实时画面，规避 Android 常规 `MediaProjection` 弹窗与状态栏录屏图标。其前台保活采用 1% 音量循环播放内置静音文件 `res/raw/ka_silence.wav`，使系统误判为活跃媒体播放从而避免后台回收；此外，导航受阻时可将 UI 节点树上报服务器等待动态点击方案（ESET 推测其后端可能结合 AI 解析未知界面）。
* **`ArcticRAT` 模块化多端口与 LLM 集成架构**：采用多端口原始 TCP 通道分离控制、HVNC 画面（JPEG 帧流）、无障碍界面树重绘与实时麦克风回传（主控 `9999`、HVNC `8888`、投屏 `5055`、节点重绘 `5058`、语音 `5000`），并通过采集当前壁纸与设备状态（`DEVINFO`）规避沙箱检测。其关键演进包括：投放期利用空路由 `VpnService` 拦截安全遥测、利用 Android `NsdManager` 发现本地 `_adb-tls-pairing._tcp` 服务实现无线 ADB 提权及系统锁屏控制、以及在端侧直连 xAI API 对窃取的应用列表与短信进行自动化金融价值提纯并缓存于 `/storage/emulated/0/config/` 分类目录下。
* **Smishing Triad 钓鱼基础设施特征**：大量短周期 `.icu` 与仿冒 `.com`/`.top` 域名经特定注册商批量生成并复用与既往仿冒阿联酋身份局/邮政活动一致的前端钓鱼框架，配合逾 10 套动态模板规避垃圾邮件过滤。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: New Spyware Campaigns (ProSpy & ToSpy) Target Privacy-Conscious Android Users in the UAE (2025-10-02)](https://www.eset.com/blog/en/research/new-spyware-campaigns-target-privacy-conscious-android-users-uae)
  * [Resecurity: Cybercriminals Impersonate Dubai Police & UAE PASS to Defraud Consumers (2024-12-11)](https://www.resecurity.com/blog/article/cybercriminals-impersonate-dubai-police-to-defraud-consumers-in-the-uae-smishing-triad-in-action)
  * [ESET Research: Silent Takeover — TZRat Secretly Streams Screens in UAE & Romania (2026-12-01)](https://www.eset.com/blog/en/research/silent-takeover-new-android-malware-secretly-streams-screens)
  * [Zimperium: Uncovering ArcticRAT — AI-Powered Android RAT with Carrier USSD Execution (2026-11-12)](https://zimperium.com/blog/arcticrat-ai-powered-android-rat)
  * [Zimperium: Mobile Banking Fraud 2026 in Europe, Middle East & Africa (2026-08-25)](https://zimperium.com/blog/mobile-banking-fraud-2026-malware-is-actively-targeting-mobile-banking-apps-in-europe-middle-east-africa)
