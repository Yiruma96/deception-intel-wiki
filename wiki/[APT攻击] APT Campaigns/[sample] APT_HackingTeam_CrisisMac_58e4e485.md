# [sample] APT_HackingTeam_CrisisMac_58e4e485（Hacking Team 商业间谍软件 OSX.Crisis/Morcut macOS 植入体实样）

* **攻击类型**：商业间谍软件（Commercial Spyware）与虚假安装器社会工程投递（伪装 Adobe Flash / Java Applet 安装载体 + 后台音视频、屏幕与击键监控）
* **活跃时间与地区**：历史在野样本（Objective-See 样本库长期归档） · 面向全球高价值目标的商业监控行动（关联主事件档案：`[[[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件]]`） · 样本指标：单包落盘实体 `install` 体积 791,264 字节，符号表高度裁剪（`sym_count=18`）
* **涉事软件与样本**：
  * **开发商与恶意家族**：意大利 **Hacking Team** / `OSX.Crisis`（又名 `Morcut`）
  * **伪装载体（同族公开报告）**：Adobe Flash Player 安装/更新程序、Java Applet 载体
  * **载荷形态与代码签名**：32 位 `i386` Mach-O 可执行体（`install`，`791,264` 字节，文件头魔数 `cefaedfe07000000`，`ncmds=15`，`sym_count=18`）；**完全无签名**（`signed=false`，无 `Entitlements` 与签名证书链）
  * **高敏框架与行为边界**：同族动态报告（Intego / Objective-See）披露其链接 `CoreAudio`、`AppKit`、`Cocoa`、`ApplicationServices` 并实施 `launchd` 驻留；本地落盘实体 `install` 经高度符号裁剪，无明文 URL、导入 API 符号或行为字符串，静态信号命中 `TCC_PERM`
  * **样本哈希与本地样本总库路径**：
    * 主载荷 `install` SHA-256：`58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273`
    * 原始归档包 `Crisis (Morcut).zip` SHA-256：`3152702dfe63c464d83761a7410afb17ef003efd17e56f61d41b60c904f61c7f`（Objective-See 样本池，归档密码 `infect3d`）
    * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.Crisis-HackingTeam_58e4e4853c6c_Crisis (Morcut).zip`
    * 样本总库载荷：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.Crisis-HackingTeam_58e4e4853c6cfbb4.bin`
    * 本地解包实体：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\58e4e4853c6cfbb4\install`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与投递（虚假 Flash / Java 安装载体诱导）

* **行为序列与强迫交互**：
  1. 依据 Intego 与 Objective-See 对 `OSX.Crisis (Morcut)` 家族的同族动态分析，攻击者通过恶意网站或定向邮件向受害者投递伪装为 Adobe Flash Player 安装/更新程序或 Java Applet 载体的软件包。
  2. 受害者下载并打开解包后的主执行载体 `install`（791,264 字节）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段邮件或网页的逐字诱骗原话（本地静态二进制 `install` 中亦未检出明文 URL 或诱导文案字符串）。

#### 阶段 2：规避签名校验与假安装向导交互诱导

* **行为序列与强迫交互**：
  1. 本地实样 `install` 为完全未签名的 32 位 `i386` Mach-O 可执行文件（`signed=false`，无 `Entitlements` 与开发者证书背书），在触发系统未签名应用拦截时依赖社会工程诱导受害者手动放行执行。
  2. 依据 Intego 同族公开报告，`OSX.Crisis` 启动后呈现伪造的 Adobe Flash Player 安装向导界面，界面包含产品图标、安装进度条与单一主操作按钮，诱导受害者点击确认安装，趁机在后台完成植入体释放与自我隐藏。
* **真实诱骗原话 / 界面文案**：

> **【原文转述界面元素（Intego 对 OSX.Crisis 同族动态行为参考）】**
> * 伪装界面呈现为「Adobe Flash Player 安装/更新程序」安装向导，窗口内包含产品图标、安装进度条与单一「Install」安装按钮，无其他配置选项。（注：本地实样 `install` 经高度静态裁剪，二进制内不含上述 UI 文案明文。）

#### 阶段 3：系统权限触达与 `launchd` 后台持久化

* **行为序列与强迫交互**：
  1. 同族动态分析表明，安装动作完成后植入体随即自我隐藏并写入 `launchd` 开机自启配置项，建立系统级持久化驻留。
  2. 在隐私与设备权限方面，本地实样静态特征信号命中 `TCC_PERM` 类别；同族运行期行为涉及访问用户文档目录、屏幕截取与麦克风录音等高敏权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全量音视频监听、击键窃密与加密 C2 回传

* **行为序列与强迫交互**：
  1. 依据 Intego 与 Objective-See 同族分析，`OSX.Crisis (Morcut)` 植入体在后台静默运行，借助 `CoreAudio` 实施麦克风音频监听，利用 `AppKit` / `Cocoa` / `ApplicationServices` 实施全量屏幕截取、键盘击键记录、全量应用使用状态监控，并窃取浏览器数据、即时通讯记录及用户本地文档。
  2. 窃取数据通过加密信道回传至远程 C2 服务器，植入体同时支持远程指令下发与自我更新。（注：本地单包实体 `install` 经高度符号裁剪与反静态处理，静态层面未直接保留上述框架导入表、明文 API 或 C2 地址，相关监视与外传特征源自同族动态参考。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高度裁剪的 32 位 Mach-O 静态边界实测**：
  ```text
  文件路径: install
  文件大小: 791,264 bytes
  SHA-256:  58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273
  魔数头:   cefaedfe07000000 (MH_MAGIC + CPU_TYPE_I386, 32-bit i386 Mach-O)
  加载命令: ncmds = 15
  符号计数: sym_count = 18
  代码签名: signed = false (无 Entitlements，无证书链)
  静态信号: TCC_PERM
  ```
* **反静态分析与载荷遮蔽特征**：
  * 本地落盘二进制 `install` 符号表仅保留 18 项，`api_symbols`、`urls`、`high_value_strings` 与明文框架依赖表均为空，呈现出高度裁剪与静态不透明特征，仅能在静态层确认其为无签名 32 位 `i386` Mach-O 可执行文件，具体音视频监控与 `launchd` 驻留行为需结合运行期动态观测或同族样本交叉印证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样逆向归档（原档案未附外部网页报告 URL；同族行为链参考 Intego 与 Objective-See 对 `OSX.Crisis/Morcut` 的公开分析，关联主事件档案见 `wiki/[APT攻击] APT Campaigns/[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件.md`）。
* **真实下载样本**：
  * `OSX.Crisis-HackingTeam`（`install`）| SHA-256：`58e4e4853c6cfbb43afd49e5238046596ee5b78eca439c7d76bd95a34115a273` | 归档 `Crisis (Morcut).zip` SHA-256：`3152702dfe63c464d83761a7410afb17ef003efd17e56f61d41b60c904f61c7f` | 来源：`Objective-See 本地样本库` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.Crisis-HackingTeam_58e4e4853c6c_Crisis (Morcut).zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.Crisis-HackingTeam_58e4e4853c6cfbb4.bin`
