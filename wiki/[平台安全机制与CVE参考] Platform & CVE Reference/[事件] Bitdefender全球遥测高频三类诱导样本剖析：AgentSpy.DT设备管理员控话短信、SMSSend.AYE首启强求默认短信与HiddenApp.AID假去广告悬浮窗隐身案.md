# [事件] Bitdefender全球遥测高频三类诱导样本剖析：AgentSpy.DT设备管理员控话短信、SMSSend.AYE首启强求默认短信与HiddenApp.AID假去广告悬浮窗隐身案

* **攻击类型**：Android 高危权限诱导与隐身流氓/银行木马集群（首次启动抢占默认短信角色、伪装去广告应用索取悬浮窗后隐藏桌面图标、释放加密模块诱导授予设备管理员权限与电话/短信管理权、伪装 Play 应用诱开无障碍录屏与 VNC 远控）
* **活跃时间与地区**：2023 年 1 月（2023 年 2 月 28 日发布遥测简报）与 2023 年末至 2024 年 1 月（2024 年 1 月 23 日发布遥测简报，文中统计期表述为 December 2024） · 全球范围 Android 受保护终端 · 定量遥测背景：Bitdefender 依托全球数亿台受保护端点及超过 150 家技术授权 OEM 生态收集遥测，实验室每分钟发现 400+ 新威胁、每日校验 300 亿次威胁查询；两期月度简报均将上述诱导样本列为全球 Android 木马遥测 Top 10 代表家族。
* **涉事软件与样本**：
  * **重点权限诱导与银行木马家族**：`AgentSpy.DT`、`SMSSend.AYE`、`HiddenApp.AID`、`Marcher.AR`、`Banker.XJ`、`Banker.ACI` / `Banker.YI`、`Banker.ACX`、`Banker.ZF` / `Banker.ZX`。
  * **同期上榜关联恶意家族**：`Downloader.DN`、`SpyAgent.JA`、`SpyAgent.GC`、`SMSSend.AZI`、`Agent.AYU`、`Triada.LC`、`Pandora.C` / `Agent.AYD`、`Agent.gQOWK`。
  * **伪装目标与诱导权限**：伪装 AdBlock（广告拦截）应用、Google Play 商店应用、合法实用工具及热门应用（`Google`、`Facebook`、日本佐川急便 `Sagawa Express` 等）、即时通讯应用与韩国/全球银行应用；核心诱导权限包括默认短信应用角色（Default SMS application）、悬浮窗权限（Display on top of other apps）、设备管理员权限（Device Admin）、无障碍服务权限（Accessibility permissions）以及通话、短信、联系人、麦克风、摄像头与地理位置（Geolocation）权限。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门工具、正规商店与本地服务伪装及下载释放

* **行为序列与强迫交互**：
  1. **高刚需与高信任应用外壳伪装**：攻击者针对用户高频需求与信任品牌制作仿冒或重打包 APK：
     - `HiddenApp.AID` 精准冒充广受欢迎的广告拦截（AdBlock）应用；
     - `Marcher.AR` 伪装为 Google Play 商店合法应用；
     - `Banker.ACI` / `Banker.YI` 采用多态形态冒充 `Google`、`Facebook`、`Sagawa Express`（佐川急便）等知名应用；
     - `Banker.ACX` 与 `Banker.ZF` / `Banker.ZX` 直接伪装为韩国银行或目标银行官方客户端；
     - `Downloader.DN`、`Agent.AYU`、`Agent.gQOWK` 则从 Google 应用商店提取热门工具或即时通讯应用，经深度混淆并捆绑侵扰式广告或间谍模块后重新打包分发。
  2. **加密子模块落地释放**：`AgentSpy.DT` 与 `Banker.XJ` 在宿主安装包完成安装后，于端侧动态释放并安装内置的加密恶意模块以规避早期静态扫描。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：首启直奔高危系统权限与默认应用角色诱导

* **行为序列与强迫交互**：
  1. **分支 A — 首启强求切换默认短信应用（`SMSSend.AYE`）**：样本在首次启动运行（on the first run）时即向用户弹出系统确认请求，直接请求用户同意将其注册为设备的**默认短信应用（Default SMS application）**。
  2. **分支 B — 首启借“去广告”索取悬浮窗权限（`HiddenApp.AID`）**：伪装为 AdBlock 的样本在首次运行时以功能运行为名，向用户请求“**显示在其他应用上层（Display on top of other apps）**”的悬浮窗叠加权限。
  3. **分支 C — 诱导开启设备管理员与通话短信全权（`AgentSpy.DT`、`Banker.XJ`）**：释放加密模块后，进一步诱导授予**设备管理员权限（Device Admin privileges）**，并获取管理电话通话与收发短信权限。
  4. **分支 D — 诱开无障碍服务与全量隐私权限（`Marcher.AR`、`Banker.ZF`/`ZX`）**：`Marcher.AR` 尝试诱导用户授予**无障碍权限（Accessibility permissions）**；`Banker.ZF` / `Banker.ZX` 不仅在首次运行时索要联系人、麦克风、地理位置与摄像头权限，还在应用内模仿与银行客服的对话场景降低受害者戒备。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `SMSSend.AYE` 在首次启动时弹出系统同意请求，诱导用户将其设置为默认短信应用（tries to register as the default SMS application on the first run by requesting the consent of the user）。
> * `HiddenApp.AID` 冒充 AdBlock 应用并在首次运行时以功能需求名义请求“显示在其他应用上层”权限（asks permission to display on top of other apps）。
> * `Banker.ZF` / `Banker.ZX` 在界面中伪装成银行应用并模仿与银行客服的沟通对话（disguise themselves as banking apps and can imitate conversation with customer support），同时在首启时请求访问联系人、麦克风、地理位置与摄像头权限。

#### 阶段 3：桌面隐身驻留与真机银行客户端替换探测

* **行为序列与强迫交互**：
  1. **获权即从桌面启动器隐身（`HiddenApp.AID`）**：一旦成功拿到“显示在其他应用上层”权限，`HiddenApp.AID` 随即利用该权限机制隐藏自身在桌面启动器（launcher）中的图标，使用户难以在常规应用列表中发现或卸载该流氓软件。
  2. **设备端已装银行 App 探测与木马化替换（`Banker.ACI` / `Banker.YI`）**：安装后自动扫描定位受害者手机中已安装的正版银行应用，并尝试从 C&C 服务器下载对应银行的木马化版本加以替换或覆盖。
  3. **持久化 C&C 信道建立**：`AgentSpy.DT`、`Banker.XJ`、`Triada.LC` 等在权限落地后向 C&C 服务器回连注册，上传设备指纹（如 `Triada.LC` 采集 Device IDs、Subscriber IDs 与 MAC 地址）并等待远端下发后续载荷链接或操作指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：短信全量拦截、击键与 VNC 录屏监控及高危远程指令收割

* **行为序列与强迫交互**：
  1. **双向短信全量转发与高费率盗扣**：取得默认短信角色或短信管理权的 `SMSSend.AYE`、`AgentSpy.DT`、`Banker.XJ` 全量收集受害者收发的所有短信内容并回传至 C&C 服务器；`SMSSend.AZI` 还可按指令自动外发短信，用于发起短信钓鱼（SMiShing）或向高资费增值号码发信套现。
  2. **无障碍击键捕获与 VNC 实时录屏**：`Marcher.AR` 依托无障碍权限实时捕获用户全部击键输入，并激活内置 VNC 屏幕录制功能完整记录用户在手机上的全部屏幕操作轨迹。
  3. **侵扰式霸屏广告与音视频/文件窃密**：`HiddenApp.AID` 与 `Agent.gQOWK` 在用户日常使用手机期间持续投放干扰性广告；`Agent.AYU`、`SpyAgent.JA`、`Banker.ACX` 与 `Banker.ZF`/`ZX` 根据 C&C 指令秘密开启麦克风录音与摄像头录像，并批量上传短信、通话记录、通讯录、GPS 位置及指定本地文件；同期 `Pandora.C` / `Agent.AYD` 甚至获取 C&C 地址、修改系统文件并将设备改造为执行 TCP/UDP 洪水与反向 Shell 的 DDoS 僵尸节点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bitdefender Threat Debrief (Jan 2024): AgentSpy.DT Device Admin, HiddenApp.AID Fake Adblock Overlay & Marcher.AR VNC - Bitdefender](https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-threat-debrief-january-2024)
  * [Bitdefender Threat Debrief (Feb 2023): SMSSend.AYE First-Run Default SMS Consent & Banker.ACI Trojanized Banking Apps - Bitdefender](https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-threat-debrief-february-2023)
