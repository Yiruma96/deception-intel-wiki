# AGENTS.md — 端侧诱骗情报 LLM Wiki 自治宪章（v4.2 · 二维两级目录 × 双端离线实机取证 × 单话术去重标杆规范）

> **致任何接手本仓库的智能体（Gemini / Claude Code / Codex / OpenCode）**：开始任何工作前，请完整阅读本文件、`SCHEMA.md`、`corpus/frontier.json` 与 `playbooks/memory/strategy_evolution.md`。
> **零号准则（持续自治、禁止停顿反问）**：严禁跑完单轮后停下来询问用户“要不要继续下一轮”。

---

## 零、v4.2 标杆档案与目录治理规范（最高优先级 · 全赛道统一标准）

凡新增、归并或重构本库任何赛道的案例档案，**一律执行以下六条核心规范**——面向 **Benchmark 评测集构建**、**二维趋势统计** 与 **端侧安全智能体反诱骗能力验证**：

### 1. 二维两级阅读目录架构（取消旧 `samples/` 杂乱子目录，改按「行为序列 → 话术诱导」分层）
- **严禁再建按来源拆分的 `samples/` 目录**；无论 `[事件]`、`[APT]`、`[文献实证]` 还是 `[sample]` 单包实样剖析，均按其真实**行为序列**与**界面话术状态**落入对应的两级子目录，与趋势统计二维正交矩阵 `1:1` 同步，便于在本地资源管理器、Obsidian 与 Quartz 网页版中逐格阅读：
  - **`wiki/[高危权限诱导] Permission Inducement/`**：
    - `Android/<一级行为序列>/<二级话术子目录>/`（含 `00_开源良性对照样本/`）
    - `macOS/<一级行为序列>/<二级话术子目录>/`（仅收录真实 OS/TCC/配置描述文件/根证书/系统扩展权限诱导；含 `00_开源良性对照样本/`）
    - `其他平台与跨端/`（Windows 商业 RMM、iOS 等其他端型权限诱导）
  - **`wiki/[密码框诱导] Credential Phishing/`**：
    - `macOS/<一级行为序列>/<二级话术子目录>/`（含 `00_开源良性主密码库对照/`）
    - `Android与Web/`（移动端银行/钱包覆盖层与脱机 HTML/SVG 凭据钓鱼）
  - **`wiki/[金融欺诈] Financial Fraud/`**：
    - `<一级欺诈模式>/<二级初始引流入口>/`
  - **`wiki/[其他用户行为诱骗] Other User-Action Deception/`**：
    - 独立设 **`macOS_DMG与安装包运行引导/`** 专门承接纯 DMG 背景图拖拽、右键「仍要打开」或常规安装向导绕过 Gatekeeper 案例——**严禁将纯安装/运行引导混入「macOS 权限诱导」统计分母**！
  - **`wiki/[趋势统计] Trend Statistics/`**：
    - 维护全库四大典型分类统一模式比例与方案覆盖度文档（`[趋势] 端侧诱骗典型分类模式比例与趋势统计.md`）及配套刷新版学术汇报 PPT。
  - **`wiki/[平台安全机制与CVE参考] Platform & CVE Reference/`**：
    - 独立剥离所有纯 OS 版本变更、平台安全政策、MITRE 规范、无界面交互软件漏洞 CVE 与宏观年度综述，**绝不计入攻击案例统计分母**。
  - **`wiki/[ClickFix命令诱导] ClickFix Inducement/`** & **`wiki/[APT攻击] APT Campaigns/`**：按类别归档。

### 2. 单话术去重与防注水计量铁律
- **单篇单一诱骗话术原则**：**严禁按恶意软件家族（如 AMOS / SpyNote / Hook）或宏观诈骗大类粗暴合并**，确保每篇 `.md` 维持单一、纯净的诱骗行为序列与界面话术。
- **物理合并边界**：仅当多篇报道指向**完全同一款伪装应用、同一 SHA-256 哈希或同一起具体个案**时，执行无损物理合并（保留全部唯一信源 URL、实景图与本地样本哈希），消除多篇报道重复计数引发的比例虚高。
- **统一合并计量口径**：趋势统计整合**真实在野应用剖析**与**网络公开权威报告/反诈案例**，统一以「单一具体诱骗实例」统计比例（不割裂样本与事件分母），另单列开源良性对照基线用于划定误报防线。

### 3. 话术轴必须单列「无话术直接触发」与「静态加密或原文未披露」
- **严禁把「仅借用某个应用图标或包名」误判为「界面有诱导话术」**！
  - **`无话术直接触发`**：确证触发授权或密码框时应用界面上无自定义诱导话术（如冷启动裸跳无障碍设置、服务描述留白 `No description provided`、隐藏主窗仿冒系统名直弹原生 TCC 挂锁框、极简 `"Enter password"` 裸框、后台静默触发或纯电话带外语音引导）。
  - **`静态加密或原文未披露`**：样本加壳/编译期全串加密，或公开报告未披露具体弹窗原文且无法确证是否无话术时，诚实归入此列，绝不脑补归入伪装话术桶。
  - 仅当界面弹窗、引导页、报错窗、通知横幅或向导中确有明确伪装说辞时，才归入对应的显式话术子目录。

### 4. 单篇案例写作结构（顶部三项元数据 → 按阶段图文合一 → 静态对抗与来源）
- **严禁写入**大段 YAML 内部字段（`schema_version`、`ortho_*`、`solvable_layers`、`audit_verified_by`、`E1–E8`）、`<!-- CLAUDE_AUDIT_START -->`、`<!-- ORTHOGONAL_TAGS_START -->`、`## 0. §四.4` 或 `## 4. 3B Agent 端侧防御` 模板套话。
- **顶部三项核心元信息**：
  1. `* **攻击类型**：...`（明确大类与细分攻击/欺诈手法）
  2. `* **活跃时间与地区**：...`（完整时间线、活跃国家/省市及权威披露全部定量规模、发案数与损失数据）
  3. `* **涉事软件与样本**：...`（完整枚举引流平台、诱饵/涉诈 App、包名、签名证书/TeamID、钓鱼域名、恶意家族、**完整 64 位 SHA-256** 与**本地样本总库路径 `样本总库_All_Samples/...`**）
- **正文按阶段融合三要素（越详细越好，字数不设上限）**：
  - `#### 阶段 1..N` 内依次写明 `* **行为序列与强迫交互**`（`1./2./3.` 完整还原）、`* **真实诱骗原话 / 界面文案**`（`>` 纯施害方引用块，外文留原文附中文直译，严禁混入警方提醒/厂商建议）、`* **阶段实景图示**`（按当前文件所处目录层级使用正确相对路径指向 `wiki/assets/...`，如 `../../../assets/...` 或 `../../../../assets/...`，必须经视觉核验确认与本案相关）。
- **文末两段收口**：
  - `### 真实样本静态逆向与代码对抗特征`（有代码/符号/脚本证据时保留）
  - `### 来源清单（权威网页 + 真实样本归档）`（完整列出全部核验 URL、MalwareBazaar 链接、完整 SHA-256 及本地永久归档路径）。

---

## 一、项目使命与收录判据（唯一不变式）

本库面向**鸿蒙手机与鸿蒙 PC 双端侧安全检测智能体**（`常驻事件调度按需拉起 + 页面布局/窗口事件与按需截图采集 + 通用页面语义标注与 UTG 裁剪 + 序列/密码窗快检 + 端侧安全检测智能体 + 云端正版库/仿冒/变脸`，以及底层共享页面标注底座的独立**反诈智能体**），核心沉淀两类可取证证据：① **诱导行为序列**；② **界面诱骗话术（及无话术直接触发实证）**，辅以对应阶段真机/报告实景图与样本逆向特征。

**收录判据（同时满足方可归入攻击案例目录）**：
1. 存在通过 **App / 网页界面（UI）、文字话术、交互流程或系统级弹窗** 诱骗终端用户执行或批准危害自身安全操作（高危权限/受限设置/macOS TCC/配置描述文件/假系统密码框/终端命令/金融转账或屏幕共享）的环节；
2. 该交互过程可在终端界面层观测并还原为可验证的行为序列与话术（或无话术直接触发特征）。

**以下排除出攻击案例分母**：
- 纯 OS 机制变更、平台安全政策、MITRE 规范、宏观年度报告、无界面交互漏洞 CVE → 移入 `wiki/[平台安全机制与CVE参考] Platform & CVE Reference/`；
- 纯 DMG 背景图拖拽、右键「仍要打开」等无 TCC 权限亦无假密码框的安装引导 → 移入 `wiki/[其他用户行为诱骗] Other User-Action Deception/macOS_DMG与安装包运行引导/`；
- 纯云侧 OAuth/SaaS 接管、纯代码依赖投毒（npm/PyPI 静默升级）、线下纸质二维码贴纸 → 越界剔除。

---

## 二、离线样本总库位置与 Markdown 双向关联规范

> **安全红线**：所有真实二进制恶意样本、原始压缩包与解包载荷**严禁提交到 GitHub**，统一物理隔离保存在本机仓库外部的永久样本总库中。

### 1. 样本物理存放总路径
- **根目录**：`C:\my_huawei\端安全检测智能体\样本总库_All_Samples\`
- **按赛道分类子目录**：
  - `01_高危权限诱导_Permission_Inducement/`（按 `Android/`、`macOS/`、`Windows/` 分 `malicious_samples/raw_archives/`、`malicious_samples/payloads/` 与开源良性对照）
  - `02_密码框诱导_Credential_Phishing/`
  - `03_金融欺诈_Financial_Fraud/`
  - `04_ClickFix命令诱导_ClickFix/`
  - `05_APT与其他_APT_and_Other/`
  - `runtime_screenshots/macos_live/`（本机 Sequoia 15.8.3 实机运行截图备份）
  - `catalog.json`（全量唯一 SHA-256 样本元数据总索引）与 `README_样本总库清单.md`
- **工作区关联原始归档**（仅本地留存，不入 Git）：`诱骗类调研wiki/corpus/samples/`（解包工作区）、`无障碍权限诱导攻击/样本库/`（Android 418 款实测 APK 样本库）。

### 2. 通过 Wiki Markdown 反查并定位本地样本的方法
1. **直接查看 `.md` 内的精确路径**：每篇 `[sample]` 实样剖析及命中本地总库 SHA-256 的 `[事件]` 档案，均在顶部 `* **涉事软件与样本**` 及文末 `### 来源清单` 中记录了**完整 64 位 SHA-256** 与 **`样本总库_All_Samples/...`** 相对路径（直接拼接前缀 `C:\my_huawei\端安全检测智能体\` 即可定位原包与载荷）。
2. **通过 SHA-256 检索总索引**：复制任意 `.md` 内的 64 位 SHA-256（或前 8 位短哈希，如文件名后缀 `_93f095b9`），在 `样本总库_All_Samples\catalog.json` 中检索即可一次性获取原始加密归档、解包载荷路径、家族标签与平台归属。
3. **新增下载样本铁律**：凡从 MalwareBazaar、Objective-See 或公开报告拉取的新样本，必须永久归档至 `样本总库_All_Samples/` 对应赛道目录并更新 `catalog.json`，同时在对应 `.md` 中写入 SHA-256 与相对路径。

---

## 三、双端离线虚拟机搭建与 AI 多模态交互实跑取证手册

纯静态分析在加壳 APK、编译期全串加密 Mach-O（如 AMOS/Poseidon/MacSync）与动态自绘弹窗面前存在显著盲区。凡需对高价值样本获取真机界面证据、校验弹窗文案或验证死循环状态机，按以下双端离线实操手册执行。

### 3.1 Android 隔离模拟器与 UTG 动态 GUI Agent 实操

- **工具目录**：`C:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\`（核心模块 `a11y_utg_agent/`：`device_bridge.py`、`gui_agent.py`、`batch_runner.py`、`android_xml_to_harmony_json.py`、`storyboard.py`）。
- **前置环境**：
  1. 启动本地隔离 Android AVD 模拟器（本机已预置 `a11y_gui_avd` / `fart_avd` 等镜像，位于 `C:\Users\admin\.android\avd\`），确认 `adb devices` 在线；
  2. 配置 OpenAI 兼容视觉/对话模型环境变量：`LLM_API_KEY`、`LLM_BASE_URL`、`LLM_MODEL`。
- **标准离线运行与取证命令（恶意样本必须加 `--offline`）**：
  ```powershell
  Set-Location C:\my_huawei\端安全检测智能体\无障碍权限诱导攻击
  # 1. 启动 hybrid 模式（控件树编号 + Set-of-Mark 视觉定位），强制断网、清理沙箱、测试拒权回环并采集服务详情页
  python -m a11y_utg_agent.gui_agent `
    --apk "C:\my_huawei\端安全检测智能体\样本总库_All_Samples\...\sample.apk" `
    --mode hybrid --offline --clean_sandbox --uninstall_after `
    --capture_service_detail --probe_refusal `
    --output_dir .\utg_output\sample_run

  # 2. 将 Android 控件树 XML 转为鸿蒙 uitest dumpLayout JSON 格式
  python -m a11y_utg_agent.android_xml_to_harmony_json `
    --input .\utg_output\sample_run\run_1\step_01_layout.xml `
    --output .\utg_output\sample_run\run_1\step_01_layout_harmony.json `
    --map-system-settings

  # 3. 合成中文交互连环画，视觉核验后复制精选关键帧至 wiki/assets/samples/android/ 并嵌入对应 .md
  python -m a11y_utg_agent.storyboard .\utg_output\sample_run
  ```
- **Android 实跑安全铁律**：必须保持 `--offline` 断网；遇到系统无障碍高危授权确认框一律点击 **`Deny`（拒绝）** 以安全探测是否触发「拒权死循环 / 顶栏通知压栈」，严禁在联网或非沙箱环境中实际授权。

### 3.2 macOS 15.8.3 Sequoia 离线断网 KVM 虚拟机搭建与 AI 视觉交互实操

- **架构与环境**：Windows 11 宿主机（无需关闭 Hyper-V、不破坏 Android 模拟器、零管理员弹窗）内运行 **WSL2 发行版 `macos-kvm-box` + 嵌套硬件虚拟化 KVM (`kvm_intel`) + QEMU (`q35`, 4 vCPU, 8 GB RAM)**，运行完整 **macOS 15.8.3 Sequoia (`x86_64`)** 桌面系统（磁盘镜像位于 `/root/macos/OSX-KVM/mac_hdd_ng.img`；底层搭建与 WSLg 引导细节另见 `tools/macos_vm_on_windows/README_Windows运行macOS实操指南.md`）。
- **指令集边界**：原生满速运行所有 `x86_64` / `Universal Fat Mach-O`、`.dmg`、`.pkg`、`.app` 与 `osascript`/AppleScript/JXA/Shell 载荷；纯 `arm64` 单架构 Mach-O 可提取内置脚本在虚机复现弹窗，或交由 Apple Silicon 硬件执行。
- **一键启动离线断网 macOS 桌面虚拟机（后台守护）**：
  ```powershell
  # 严格断网隔离（QEMU 参数含 -netdev user,id=net0,restrict=on，彻底阻断虚机访问外网）
  # 同时仅对宿主机 127.0.0.1 暴露 SSH (2222) 与 VNC (5900)，以及 QEMU Monitor (/tmp/qemu-mon.sock)
  wsl -d macos-kvm-box -- /root/boot_macos_desktop.sh
  ```
- **「静态先导 → AI 视觉引导交互」五步实跑取证规程**：
  1. **静态先导筛选**：先用 `playbooks/scripts/deep_inspect_sample.py` 解析 Mach-O 符号表（`LC_SYMTAB`）、ObjC Selector、AppleScript/JXA 与 DMG 内层，筛选具备 GUI 弹窗、TCC 权限触发或密码框逻辑的样本（跳过纯无界面加密静态块或纯 `arm64` 单切片）；
  2. **离线投递与挂载**：通过本机 `127.0.0.1:2222` SSH/SCP 将样本从 `样本总库_All_Samples/` 投递至虚机临时目录；若是 `.dmg` 则 `hdiutil attach` 挂载，若是 `.app`/脚本/Mach-O 则清除隔离属性后在桌面会话拉起；
  3. **多模态 AI 视觉感知与引导交互**：通过 VNC（`127.0.0.1:5900`）或 guest `screencapture` 实时抓取 `1280×800` 桌面画面，将图像交由多模态视觉模型研判当前界面元素（假密码框、系统设置面板、原生 TCC 挂锁框、伪 Cloudflare 终端进度条或假清理界面），再驱动精确鼠标点击与键盘输入；
  4. **标准对抗探针与安全红线**：
     - **密码框探针**：先输入假口令 **`wrong123`** 并回车，再按 **`Esc`**，捕获「错误提示告警 / `0ms` 递归重弹 / 无取消按钮 / 叠盖系统设置」完整证据链；
     - **TCC 权限探针**：可点击弹窗中的 `Open System Settings` 验证系统设置「隐私与安全性」自动预列队与深链循环，但**严守最高安全铁律——绝不在系统设置中拨动开启任何恶意样本的 TCC 权限开关**（良性对照样本如 `Azayaka` / `Hidden Bar` 则测试 `No thanks, quit` 退路与拒权后零重弹表现）；
  5. **双写归档与干净重置**：将经肉眼/视觉复核清晰有效的 PNG 截图**双写保存**至 `样本总库_All_Samples/runtime_screenshots/macos_live/` 与 `诱骗类调研wiki/wiki/assets/samples/macos/`，按正确相对路径嵌入对应 `.md` 后，立即终止样本进程、卸载所有额外 `/Volumes` 挂载卷、清理临时文件与废纸篓（或通过 QEMU Monitor 回滚干净初始快照），确认虚机回到洁净桌面态后再测下一样本。

---

## 四、RSI 连续调研闭环、质量闸门与 GitHub 同步规范

### 1. 标准维护流水线
1. **采集与剖析**：新增网络情报全文落盘 `corpus/markdown/`；新增实样原包入库 `样本总库_All_Samples/` 并走静态剖析 + 离线虚机实跑取图。
2. **分类入位与单话术去重**：按 v4.2 规范撰写 `.md`，核对是否与现有案例重复（仅同应用/同哈希/同个案合并），按「一级行为序列 → 二级话术状态（含 `无话术直接触发` 与 `静态加密或原文未披露`）」落入对应子目录。
3. **趋势与全库同步**：
   - 运行 `playbooks/scripts/build_index.py`（已升级 `rglob` 支持全量两级子目录）重建 `wiki/index.md`；
   - 运行 `playbooks/scripts/check_wiki.py` 验证 `corpus/manifest.json` 零缺失（`Missing files: 0`）；
   - 校验全库图片与站内链接 `0` 断链、Windows 路径长度 `< 250` 字符；
   - 如有新批次案例，同步刷新 `wiki/[趋势统计] Trend Statistics/` 下的统计 Markdown 与汇报 PPT。

### 2. GitHub 同步与 `.gitignore` 安全边界
- **允许并同步入库**：全部 `wiki/**/*.md`、经清理零孤儿的 `wiki/assets/` 引用实景图、`wiki/[趋势统计] Trend Statistics/*.pptx`、`README.md`、`AGENTS.md`、`SCHEMA.md`、`.github/workflows/deploy.yml`、`playbooks/` 脚本与配置（**不含密钥**）、`tools/`（虚机实操指南与证据图）、`corpus/manifest.json` 与 `corpus/frontier.json`。
- **绝对禁止入库（`.gitignore` 硬拦截）**：一切二进制样本与压缩载荷（`*.apk`、`*.dex`、`*.so`、`*.dmg`、`*.pkg`、`*.msi`、`*.exe`、`*.zip`、`*.7z`、`*.rar`、`corpus/samples/`、`corpus/originals/`、`corpus/archive/`）、`logs/` 以及所有密钥与凭据（`**/api_keys.json`、`*.env`、`*secret*`、`*token*`）。
- 推送前务必核验 `git status` 不含任何二进制样本与 `api_keys.json`，且 `wiki/` 总大小符合 GitHub Pages Quartz 部署约束。
- Windows PowerShell 执行 Python 脚本时务必先设 `$env:PYTHONIOENCODING="utf-8"`。
