# [sample] Android_BankBot_Chrome_11LauncherAliases_NP_202512_e4acebba（2025-12 BankBot 仿 Chrome 浏览器 11 桌面入口别名与 NP 加壳实样）

* **攻击类型**：移动银行木马 / 安卓伪装浏览器侧载投递与多别名持久化（11 个桌面入口动态换标 + 畸形清单防解析对抗）
* **活跃时间与地区**：首次捕获于 2025 年 12 月 19 日（来源：`live_malwarebazaar`，关联欧洲分类广告与银行令牌覆盖木马威胁态势）；原文未披露本单一实样的具体发案数、受害国别分布及涉案金额
* **涉事软件与样本**：原始交付文件名 `Chrome.apk`（伪装 Google Chrome 浏览器）；据原逆向台账记录：包名 `p58nnnk6.g1yzgjjs.owr0gy`、`targetSdk=28`、声明 33 项权限及 11 个 `CATEGORY_LAUNCHER` 入口别名（含无障碍、设备管理与通知监听能力，签名证书记录为 `CN=np, L=南京, ST=江苏, C=中国`）；离线二进制实测：文件体积 `1,256,192` 字节、372 个 ZIP 条目、单个 `classes.dex`（无 `.so`、无明文 HTML）、证书目录仅 `META-INF/CERT.RSA`、`AndroidManifest.xml` 存在 `Bad CRC-32` 解析异常；恶意家族 `BankBot`；SHA-256 `e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/BankBot_e4acebbaf100_e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BankBot_e4acebbaf1008ad2.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 浏览器交付与目标版本降级策略

* **行为序列与强迫交互**：
  1. 样本主事件归档关联欧洲分类广告与银行令牌覆盖木马投递场景（`[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML`）。攻击者以 `Chrome.apk` 作为原始交付文件名，诱导受害者以「浏览器更新/安装」为由执行侧载。
  2. 据原样本逆向台账记录，该样本采用随机化包名 `p58nnnk6.g1yzgjjs.owr0gy` 并刻意将 `targetSdk` 锁定在 `28`（Android 9），以放宽系统对后台弹窗与覆盖层行为的约束。
* **真实诱骗原话 / 界面文案**：

> **【原始交付文件伪装标识】**
> * 交付文件名：`"Chrome.apk"`（模拟 Google Chrome 浏览器）

#### 阶段 2：高危权限授予与三组件协同驻留

* **行为序列与强迫交互**：
  1. 据原逆向台账记录，样本共声明 33 项权限并集成无障碍服务、设备管理器与通知监听服务三重高危组件，在安装启动后引导受害者依次授予权限以获取界面监控与验证码拦截能力。
  2. 因离线静态核验时 APK 内的 `AndroidManifest.xml` 存在 `Bad CRC-32` 解析异常且缺乏明文引导页面资产，本阶段在离线二进制层未能还原具体前端诱导弹窗文案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：11 个 `activity-alias` 桌面入口动态换标防清理

* **行为序列与强迫交互**：
  1. 据原逆向台账记录，与完全隐藏桌面图标的隐身木马相反，该样本在配置中一次性声明 **11 个 `CATEGORY_LAUNCHER` 入口别名**。
  2. 在运行期间，木马通过动态启用与禁用不同 `activity-alias`，将桌面图标与名称切换伪装为银行应用、系统设置或常见通信工具，以此掩护长期驻留并干扰受害者手动排查与卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：目标金融应用劫持与运行期窃密边界

* **行为序列与强迫交互**：
  1. 据原逆向台账记录，当受害者打开目标网银应用时，样本拟结合后台悬浮覆盖层及无障碍/通知监听能力，弹出 WebView/HTML 登录覆盖层窃取账户密码与短信/推送 2FA 验证码。
  2. 离线静盘二进制核验表明，当前 APK 容器内不含明文 `html_assets` 或 `.so` 库，主 DEX 呈静态空白特征，实际覆盖层页面与窃密逻辑需在运行期解密加载后方可呈现，静态磁盘文件中未见明文银行登录框或密码输入 UI。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器结构与静态解析阻断对抗**：
  * 离线实测 APK 总大小 `1,256,192` 字节，含 `372` 个 ZIP 条目，仅包含 `1` 个 `classes.dex` 文件，无原生 `.so` 文件与明文 HTML 资产，签名文件为 `META-INF/CERT.RSA`。
  * `AndroidManifest.xml` 触发 `Bad CRC-32` 校验异常，导致常规静态解析器无法直接提取组件与权限列表，构成典型的「畸形 ZIP/清单头静态解析阻断」对抗手段。
* **原分析台账记录的加壳与多别名特征**：
  * 主 DEX 呈静态加壳遮蔽特征（静态可读业务命中为零，ARSC 资源被抽空），原台账记录其采用 NP Manager 保护且签名证书特征为 `CN=np, L=南京, ST=江苏, C=中国`（在离线解析受阻情况下仅可确认 `META-INF/CERT.RSA` 存在）。
  * 原台账记录的 `launcher_activities=11`（`activity-alias` 动态切换）与 `targetSdk=28` 降级策略、三高危组件组合，反映了「多别名变脸 + 重度壳加密 + 畸形清单防解析」的三重对抗形态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本案源自 MalwareBazaar 在野捕获实样逆向与档案归集，无对应外部公开分析网页链接。
* **真实下载样本**：
  * `BankBot`（`Chrome.apk`）：MalwareBazaar 归档 SHA-256 [`e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca`](https://bazaar.abuse.ch/sample/e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca/)（样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/BankBot_e4acebbaf100_e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca.zip`；解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/BankBot_e4acebbaf1008ad2.apk`；本地归档备份：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e4acebbaf1008ad2\e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca.apk`）
