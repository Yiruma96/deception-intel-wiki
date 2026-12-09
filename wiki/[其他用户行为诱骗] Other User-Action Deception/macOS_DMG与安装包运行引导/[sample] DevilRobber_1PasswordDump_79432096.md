# [sample] DevilRobber 盗版软件捆绑窃密与钥匙串转储样本档案（`DevilRobber.zip`）

* **攻击类型**：高危权限诱导 · macOS 盗版软件捆绑窃密、多组件守护持久化与密码库/钥匙串窃取（`DevilRobber`）
* **活跃时间与地区**：Objective-See 历史收录样本（具体首次野外捕获年份与发案量、涉案金额在原档案中未披露） · macOS 平台（原归档内同时夹带跨平台 `DiabloMiner` 与 `lwjgl` 原生库组件）
* **涉事软件与样本**：伪装宿主应用 `Twitterrific`（盗版/破解版捆绑包）、恶意家族 `DevilRobber`、归档包 `DevilRobber.zip`（SHA-256 `2dcb34550477746f7e10228c78d8c8b267a77cbbd39ca71cc702acc64f348ebb`，体积 `9,993,441` 字节，共 `46` 个成员）、内部载荷与脚本成员 `DevilRobber/DevilRobber`、`Twitterrific/bin/launch.sh`、`mids.sh`、`acab.sh`、`kcd.scpt`、`fxagent` 及 `DiabloMiner` 挖矿组件、原档案引注核心载荷 SHA-256 `79432096c5b53c4439147911345afc7b3a9eae31b2fff38e5d0b91ed96111399`（未在当前磁盘字节核验中命中）、当前本地落盘内层锚定载荷 `DevilRobber_8de61f4bae816199.dll`（即 `natives/windows/lwjgl64.dll`，PE 格式、`305,664` 字节、SHA-256 `8de61f4bae81619964e6cde28a272b11f9a929b93a9a85d75a46faff7b8778d8`；本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/DevilRobber_8de61f4bae81_DevilRobber.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/DevilRobber_8de61f4bae816199.dll`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借用盗版「Twitterrific」应用捆绑分发与噪声混杂

* **行为序列与强迫交互**：
  1. 恶意归档 `DevilRobber.zip` 以盗版/破解版 macOS 客户端 `Twitterrific` 为载体分发，压缩包内包含 `46` 个成员，将恶意脚本/载荷与全套 `DiabloMiner` 挖矿组件及 `lwjgl`、`Jackson`、`commons` JAR/原生库混杂打包。
  2. 诱骗决策完全前置在投递阶段——用户下载并解压运行「破解版应用」即触发启动，宿主应用表面维持正常应用掩护，而在后台联动启动隐藏组件；需说明的是，当前本地总库单独提取锚定的 `lwjgl64.dll` 字节实测为合法的 LWJGL OpenGL 原生图形绑定库，本身不含弹窗或窃密代码。
* **真实诱骗原话 / 界面文案**：原文未披露盗版下载页或宿主界面具体诱骗原话（本家族特征为无专门假密码框弹窗，以「盗版/破解版 `Twitterrific`」安装包为唯一交互诱饵）。

![阶段 1 实景（同序列机制参照 · macOS 权限授权界面参照）：macOS 系统授权弹窗示例（显示「com.apple.audio.driver2 wants to make changes. / Enter your password to allow this.」），用于参照 macOS 权限诱导场景中伪装系统组件的提权/解锁面板形态](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 2：守护脚本隐匿驻留与级联启动（档案与家族文献记录）

* **行为序列与强迫交互**：
  1. 根据原档案与同家族公开分析记录，木马化宿主应用包随正常应用启动后，释放并运行 `launch.sh`、`mids.sh`、`acab.sh`、`kcd.scpt` 及 `fxagent` 等多组件脚本/守护进程（原档案记录其隐匿路径指向 `Library/evoCam4/fxagent`），并通过后台任务/启动项（`launchd`）实现持久化驻留。
  2. 同时在后台拉起 `DiabloMiner` 挖矿组件，并利用多组件相互守护维持存活；在权限诱导归类上，对应设备控制级联自启动与系统马甲掩护模式。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体前台话术。

![阶段 2 实景（同序列机制参照 · macOS 辅助功能界面参照）：macOS「Security & Privacy → Privacy → Accessibility」系统设置页参照，展示第三方组件进入「Allow the apps below to control your computer.」列表后的控制权状态](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 3：定向检索 1Password 密码库与导出系统钥匙串（原档案记录）

* **行为序列与强迫交互**：
  1. 原档案记录显示，`DevilRobber` 家族在后台执行定向凭据收割：探测本地密码管理器保险库文件 `1Password/1Password.agilekeychain`，并执行系统钥匙串导出命令 `keychain -d > s_dump.txt` 转储系统密码库内容。
  2. 同家族报告亦指出其包含键盘记录、Bitcoin 比特币钱包及用户敏感文件收集并外传的行为；同时需客观标明静态核验边界：由于当前磁盘单独锚定的内层文件是 `lwjgl64.dll`（仅导出 `Java_org_lwjgl_opengl_*` JNI 符号），而 `launch.sh` / `fxagent` / `kcd.scpt` 的具体字节尚未在单文件取证中展开，上述窃密命令与 `1Password` 检索行为系依据原档案与 DevilRobber 家族记录还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **归档包结构（`DevilRobber.zip` 实测 46 个成员）**：
  * 归档内包含 `DevilRobber/DevilRobber`、`Twitterrific/bin/launch.sh`、`mids.sh`、`acab.sh`、`kcd.scpt`、`fxagent`，以及 `DiabloMiner` 的 Windows/Solaris 启动器、多个 `lwjgl` / `Jackson` / `commons` JAR 包、`natives/windows/lwjgl64.dll`、`lwjgl.dll` 与 `natives/macosx/liblwjgl.jnilib` 等。
* **单文件字节核验边界（`DevilRobber_8de61f4bae816199.dll`）**：
  * 本地落盘锚定的 `DevilRobber_8de61f4bae816199.dll`（`305,664` 字节，SHA-256 `8de61f4bae81619964e6cde28a272b11f9a929b93a9a85d75a46faff7b8778d8`）实为 Windows PE 格式的 `natives/windows/lwjgl64.dll`，静态字符串仅见 `Java_org_lwjgl_opengl_*` JNI 导出符号，无恶意签名或 C2 字符串；另一随附 `lwjgl.dll`（`197,120` 字节）亦为 LWJGL 原生绑定库。
  * 原档案另记录针对 macOS 的特征标识：`1Password.agilekeychain`、`keychain -d > s_dump.txt`、`Library/evoCam4/fxagent`、`DiabloMiner`、`osascript` 及 `launchd` 持久化（上述 macOS 恶意脚本/二进制行为需针对归档内 `DevilRobber` / `launch.sh` / `fxagent` / `kcd.scpt` 成员进一步解包确认）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原样本档案未附可直接访问的网页报告 URL（样本归档源自 Objective-See 公开样本集，结合 Intego 对 `DevilRobber` 家族的公开技术描述整理）。
* **真实下载样本**：
  * 归档包 SHA-256：`2dcb34550477746f7e10228c78d8c8b267a77cbbd39ca71cc702acc64f348ebb`（`DevilRobber.zip`）
  * 当前落盘内层提取件 SHA-256：`8de61f4bae81619964e6cde28a272b11f9a929b93a9a85d75a46faff7b8778d8`（`lwjgl64.dll`）
  * 原档案引注核心载荷 SHA-256：`79432096c5b53c4439147911345afc7b3a9eae31b2fff38e5d0b91ed96111399`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/DevilRobber_8de61f4bae81_DevilRobber.zip`
  * 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/DevilRobber_8de61f4bae816199.dll`
