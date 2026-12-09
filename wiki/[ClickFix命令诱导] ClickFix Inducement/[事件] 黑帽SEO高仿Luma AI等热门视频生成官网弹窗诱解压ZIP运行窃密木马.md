# [事件] 黑帽SEO高仿Luma AI等热门视频生成官网弹窗诱解压ZIP运行窃密木马

* **攻击类型**：黑帽 SEO 搜索引擎投毒 · 流量过滤重定向与加密压缩包诱导执行
* **活跃时间与地区**：2025 年 1 月起持续活跃，Zscaler ThreatLabz 于 2025 年 6 月 24 日公开披露 · 全球范围（仅核心重定向域名即录得超过 440 万次点击/访问）
* **涉事软件与样本**：
  * **仿冒目标与诱饵**：热门 AI 工具主题钓鱼站（如针对 `"Luma AI blog"` 等热词优化的伪造博客及仿冒域名 `chat-gpt-5.ai`）；Legion Loader 分支同步释放多款诱饵软件（如 `Tao Raiqsuv Utils`、`Frankwo Utilities`、`Heizer Kroop Sortic`、`Kraew Loop Sols`）
  * **恶意家族**：Vidar Stealer、Lumma Stealer、Legion Loader（后续释放加密货币窃取浏览器扩展），重复访问用户则可能被导向广告软件或潜在不受欢迎程序（PUA）
  * **基础设施与载体特征**：托管于 AWS CloudFront 的恶意 JS、核心流量过滤中转域名 `gettrunkhomuto[.]info`（报告正文亦作 `getrunkhomuto[.]info`）；载荷封装为受密码保护的 ZIP 压缩包，内含约 800 MB 膨胀 NSIS 安装包（含伪装 `.docm` 组件与 AutoIT 加载器）或双层嵌套 ZIP（含密码提示图与带 `DataUploader.dll` 的 MSI 安装包）（报告未披露文件哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：黑帽 SEO 投毒与流量筛选

* **行为序列与强迫交互**：
  1. 攻击者利用黑帽 SEO 技术操纵 Google 搜索排名，使用户检索热门 AI 工具话题（如 `"Luma AI blog"`）时，仿冒 AI 主题网页位列首页前列。
  2. 访客点入网页并在页面任意位置点击后，托管于 AWS CloudFront 的恶意 JavaScript 自动触发：先检测浏览器是否运行广告拦截器或 DNS 防护组件（命中即中止恶意跳转），随后收集浏览器与访问指纹加密上报至 `gettrunkhomuto[.]info`。
  3. 服务端校验通过后返回 HTTP 302 跳转至中间页并二次核查公网 IP，据此将真实目标导流至最终木马下载页；若访客重复回访，则动态切换跳转策略，改为投递广告软件或 PUA。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 搜索引擎结果页及落地页伪装为热门 AI 工具（如 Luma AI 博客及仿冒 `chat-gpt-5.ai` 站点）的官方资讯与客户端获取页面，引导用户点击页面交互。

#### 阶段 2：诱导下载加密 ZIP 与按提示解压

* **行为序列与强迫交互**：
  1. **Vidar / Lumma Stealer 分支**：最终落地页向用户提供受密码保护的 ZIP 压缩包下载，并在页面直接给出解压密码，引导用户手动解锁解压出约 800 MB 的超大体积 NSIS 安装程序。
  2. **Legion Loader 分支**：诱导用户下载外层 ZIP 文件，解压后可见第二层加密 ZIP 与一张直接写明解锁密码的图片文件，引导用户参照图片输入密码提取最终的 MSI 安装程序。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Vidar/Lumma 分支在最终下载页面直接明示压缩包解压密码；Legion Loader 分支则通过压缩包内附带的密码展示图片提示用户输入密码以解开内层安装包。

#### 阶段 3：端内运行安装与对抗检测

* **行为序列与强迫交互**：
  1. **Vidar / Lumma 分支**：用户运行膨胀至 800 MB 的 NSIS 安装包后，程序先在后台检查并尝试终止多款常见终端安全软件进程以消除干扰，再将多目录中伪装为 `.docm` 文档的载荷碎片按序拼接为 AutoIT 加载器与混淆脚本执行。
  2. **Legion Loader 分支**：用户运行 MSI 后，程序将自身写入 `AppData` 并同步启动正版诱饵工具安装界面掩盖异常；后台经由 MSI 自定义操作调用 `DataUploader.dll` 与 C2 交互，动态获取下一阶段加密归档的解压密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Legion Loader 安装阶段启动真实软件安装向导并部署如 `Tao Raiqsuv Utils`、`Frankwo Utilities` 等诱饵实用工具界面，以正常安装反馈掩盖恶意加载。

#### 阶段 4：窃密执行与加密资产收割

* **行为序列与强迫交互**：
  1. **Vidar / Lumma 分支**：重组后的 AutoIT 加载器最终在终端释放并执行 Vidar Stealer 或 Lumma Stealer，盗取系统及浏览器中的敏感凭据与资产数据。
  2. **Legion Loader 分支**：MSI 后续自定义操作依据动态密码解压携带合法程序与恶意 DLL 的归档，借助合法进程侧载恶意 DLL 并通过进程镂空注入新建 `explorer.exe` 实例运行 Shellcode，最终植入面向加密货币窃取的恶意浏览器扩展。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高阶战术归类**：整体攻击链围绕**初始访问与环境过滤**（黑帽 SEO、CDN 托管脚本与流量指纹筛选）、**防御规避**（加密归档、体积膨胀、安全软件进程检测与 DLL 侧载/进程镂空）及**凭据与加密资产窃取**展开。
* **可信 CDN 滥用与加密流量路由**：恶意前端脚本托管于合法 AWS CloudFront，采用自定义字符集编码隐藏跳转配置，结合主流广告拦截器检测与随机密钥 XOR + Base64 封装浏览器遥测数据，实现精准的沙箱过滤与按访客动态分流。
* **多层封装与免杀投递设计**：Vidar/Lumma 分支通过加密 ZIP 规避网关扫描，并利用 800 MB 体积膨胀与 `.docm` 伪装分片绕过体积受限及静态签名引擎；Legion Loader 分支则将归档密码移至 C2 运行时动态下发并写入 MSI 属性，配合合法组件侧载与系统进程镂空提升隐蔽性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zscaler ThreatLabz: Black Hat SEO Poisoning for Fake AI Tools](https://www.zscaler.com/tw/blogs/security-research/black-hat-seo-poisoning-search-engine-results-ai-distribute-malware)
