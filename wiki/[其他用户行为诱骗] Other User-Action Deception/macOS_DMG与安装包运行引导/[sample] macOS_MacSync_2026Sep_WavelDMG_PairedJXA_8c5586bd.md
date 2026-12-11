# [sample] macOS MacSync（8c5586bd）：仿冒 Wavel.dmg 定制背景图引导绕过 Gatekeeper 与配对 JXA 投递链实样剖析

* **攻击类型**：高危权限诱导 · macOS 仿冒桌面工具 DMG 定制背景图引导绕过 Gatekeeper 与配对 JXA/AppleScript 多阶段窃密链
* **活跃时间与地区**：首次捕获日期 `2026-09-22`（与同月编译态 JXA 实样 `ed980f2f` 及 2026-09-25 第三阶段脚本 `40392d80` 构成同月 `MacSync` 完整投放链）· 全球范围（macOS 桌面端，收录于 MalwareBazaar）；容器体积 `861,854` 字节（解压后 `1,796,096` 字节），未披露具体感染总规模。
* **涉事软件与样本**：
  * **恶意家族**：`MacSync`
  * **仿冒桌面工具与原始文件名**：`Wavel`（`Wavel.dmg`，`861,854` 字节）
  * **签名状态**：无代码签名 / 未公证磁盘映像（`N/A`）
  * **关联同月配对载荷**：编译态 `JsOsaDAS` JXA 安装器（`ed980f2f`，内含 `// "Wavel" // Application installer for macOS`）、第三阶段单按钮 FDA AppleScript（`40392d80`）
  * **实样 SHA-256**：`8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254`（归档包 SHA-256：`3b0f4f12efb57f2e5553dbf2bcfd8f4d0869fb15d9af5e84bece9909d3f411cb`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacSync_8c5586bda2bb_8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacSync_8c5586bda2bbdf63.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Wavel 投递与 DMG 卷宗定制背景图交互引导

* **行为序列与强迫交互**：
  1. 攻击者通过仿冒 `Wavel` 官网或钓鱼落地页向受害者投递无签名镜像 `Wavel.dmg`（`861,854` 字节）。
  2. 受害者双击挂载磁盘映像后，Finder 窗口呈现样本内建的浅蓝色定制背景图，卡片式说明指引受害者先双击图标打开，随后按 `⌘+R` 快捷键或点击工具栏 `Run` 按钮运行，借脚本编辑器执行流降低对「无法验证开发者」警示的警觉；当遭遇 Gatekeeper 阻断时，同族引导亦指示通过「右键 → 打开」或「系统设置 → 隐私与安全性 → 仍要打开」完成侧载放行。
* **真实诱骗原话 / 界面文案**：

> **【Wavel.dmg 卷宗实提背景图文案（本样本实提）】**
> * `"Wavel"`
> * `"STEP 1: Double-click the icon"`（第 1 步：双击图标）
> * `"STEP 2: Press ⌘+R to run or click Run in toolbar"`（第 2 步：按 `⌘+R` 运行或点击工具栏中的「运行」）
> * `"Installer for macOS"`（macOS 安装程序）
>
> **【同族 Gatekeeper 绕过引导转述话术】**
> * 首次打开遭遇 Gatekeeper 拦截时，引导「右键 → 打开」或进入「系统设置 → 隐私与安全性 → 仍要打开」继续安装。

![阶段 1 实景（本样本实提原图，SHA-256 前缀 8c5586bda2bb）：浅蓝色 Wavel 安装器背景图，左侧卡片列明 STEP 1 Double-click the icon 与 STEP 2 Press ⌘+R to run or click Run in toolbar，底部标注 Installer for macOS](../../assets/samples/macos/8c5586bda2bb_dmg_background.png)

#### 阶段 2：唤起 Script Editor 脚本宿主运行配对 JXA 安装器

* **行为序列与强迫交互**：
  1. 受害者依背景图指引双击图标并按 `⌘+R` 运行后，系统唤起 `Script Editor` 等脚本宿主环境。
  2. 配对的 `MacSync` 编译态 `JsOsaDAS` JXA 安装器（`ed980f2f`，内部标注 `// "Wavel" // Application installer for macOS`）借系统脚本宿主身份执行，绕开独立未签名二进制的常规拦阻。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列脚本宿主唤起参照文案】**
> * `"Do you want to allow this website to open \"Script Editor\"?"`（是否允许此网站打开「脚本编辑器」？）
> * `"A security prompt will appear — click New Script to continue. In the Script Editor window, press Command (⌘) + R or click the ▶ Play button in the toolbar"`（将出现安全提示——点击「新建脚本」继续。在脚本编辑器窗口中，按 `Command (⌘) + R` 或点击工具栏中的 `▶` 播放按钮）

![阶段 2 实景（同行为序列实验室参照）：请求允许打开 Script Editor 并指导通过 Command + R 或工具栏 Play 按钮执行脚本以借用宿主身份权限](../../assets/samples/macos/ref_lab_jamf_reclaim_disk_fda_lure.png)

#### 阶段 3：后续 JXA/AppleScript 接管并诱导开启完全磁盘访问与窃密

* **行为序列与强迫交互**：
  1. 在同月配套的 `MacSync` 后续 JXA/AppleScript 阶段（如 `40392d80`）接管执行后，恶意逻辑通过 `osascript` 弹出伪装系统设置弹窗与密码框，诱导受害者手动放行受保护目录或完全磁盘访问权限（FDA）。
  2. 权限到手后，后续载荷随即收集浏览器配置、Keychain 钥匙串及加密钱包资产并向外回传。
* **真实诱骗原话 / 界面文案**：原文未在本 862 KB DMG 容器字节内直接披露后续阶段弹窗原话（由配套 `MacSync` 后续 JXA/AppleScript 阶段接管呈现）。

![阶段 3 实景（同行为序列真实 TCC 授权参照）：macOS TCC 受保护目录访问授权弹窗，诱导对 Desktop 等敏感文件夹或全盘访问点击 Allow 放行](../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

---

### 真实样本静态逆向与代码对抗特征

* **容器解包与背景资产实证**：`Wavel.dmg`（`861,854` 字节）为标准 UDIF 镜像（块类型 `0x2`、`0x80000005`、`0xffffffff`，解压后体积 `1,796,096` 字节），静态解包确认卷宗内嵌定制背景图像（`has_bg_image=true`，即 `8c5586bda2bb_dmg_background.png`）。
* **载荷隐匿与跨文件拆分投递特征**：在 `8c5586bd` 镜像块解包层中，静态未能提取出明文 `Mach-O` 可执行文件、脚本、`plist` 或代码签名证书（仅见 `hxxp://www[.]iec[.]ch` 标准属性声明串），前端诱骗图像与实质执行逻辑通过独立配对载荷（同月 `ed980f2f` 编译态 JXA 安装器与 `40392d80` 第三阶段脚本）拆分衔接，规避单文件静态特征扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地持久化实样与同月配对样本关联剖析的档案（无新增外部网页报道链接；关联主事件见 [MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案](../../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/macOS/01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%9B%B6%E4%B8%BB%E7%95%8C%E9%9D%A2%E9%A6%96%E5%B1%8F%E7%AA%81%E8%A2%AD%E5%BC%B9%E6%A1%86/%E4%BC%AA%E9%80%A0%E7%B3%BB%E7%BB%9F%E7%BB%84%E4%BB%B6%E6%8D%9F%E5%9D%8F%E6%88%96%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E6%8A%A5%E9%94%99%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20MacSync%E7%AA%83%E5%AF%86%E6%9C%A8%E9%A9%AC%E4%BC%AA%E8%A3%85%E5%B8%B8%E7%94%A8%E6%A1%8C%E9%9D%A2%E5%B7%A5%E5%85%B7%E4%B8%8B%E5%8F%91%E5%AE%9A%E5%88%B6%E8%83%8C%E6%99%AF%E7%A3%81%E7%9B%98%E6%98%A0%E5%83%8F%E5%9B%BE%E6%96%87%E5%BC%95%E5%AF%BC%E6%94%BE%E8%A1%8C%E5%B9%B6%E9%AA%97%E5%8F%96%E5%AF%86%E7%A0%81%E6%A1%88.md)）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：`https://bazaar.abuse.ch/sample/8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254/`
  * 实样 SHA-256：`8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254`（归档 SHA-256：`3b0f4f12efb57f2e5553dbf2bcfd8f4d0869fb15d9af5e84bece9909d3f411cb`）
  * 本地总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacSync_8c5586bda2bb_8c5586bda2bbdf63db30a0e3113ccd78bb1c0943a225d575c9eef1d992aa8254.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacSync_8c5586bda2bbdf63.dmg`
