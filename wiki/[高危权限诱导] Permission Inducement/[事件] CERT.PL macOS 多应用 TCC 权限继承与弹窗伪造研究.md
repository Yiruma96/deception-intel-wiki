# CERT.PL macOS 多应用 TCC 权限继承与弹窗伪造研究

- **追踪批次**：`Hop 210B`（v8.2.0）
- **涉及地区**：全球（macOS 桌面端用户）
- **披露/更新时间**：2025-08-01
- **所属子类**：`M1（TCC 授权诱导 + 弹窗伪造 + 权限继承）`（macOS）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

CERT.PL 于 2025 年 8 月发布系统性 macOS TCC（Transparency, Consent, and Control）绕过研究，揭示大量常见桌面应用（包括 GIMP、Mosh-Pro、MacVim 等）因内置可被外部参数调用的脚本解释器、未关闭 Electron `RunAsNode` 熔丝或保留 `com.apple.security.get-task-allow` 调试权限，导致本地低权恶意代码能够借壳可信应用身份运行。这不仅使恶意载荷静默继承宿主已获批的屏幕录制、完全磁盘访问与目录权限，还能以“受信任软件”名义弹出极具欺骗性的原生 TCC 授权请求框实施弹窗伪造（Prompt Spoofing）。

## 2. 端侧四阶段交互链

1. 【阶段1·低权载荷落地与宿主探测】恶意程序通过仿冒下载或恶意文档以普通用户权限落地，扫描 `/Applications` 枚举已安装且带有可滥用解释器、`RunAsNode` 或调试 entitlement 的高信誉应用。
2. 【阶段2·借壳启动可信宿主进程】通过环境变量（如 `ELECTRON_RUN_AS_NODE`）、命令行参数或解释器入口将恶意逻辑注入或挂载至受信任签名应用进程上下文中执行。
3. 【阶段3·TCC 静默继承或弹窗伪造】若宿主已获 TCC 授权，恶意载荷直接静默读取 `~/Documents`、屏幕画面或摄像头；若尚未授权，则触发原生 macOS TCC 弹窗——但弹窗显示的请求者是用户信赖的常用软件名而非恶意程序。
4. 【阶段4·高敏隐私数据窃取】受害者因信任宿主应用点击“允许”后，攻击者长期持有对应 TCC 隐私访问能力并持续外传敏感文件与音视频流。

## 3. 核心要点提炼

- 揭示了 macOS TCC 模型以“父/签名应用身份”为授权主体的结构性弱点：一旦宿主应用暴露解释器或 `RunAsNode` 入口，TCC 弹窗身份归属即可被彻底伪造。
- 区分两类端侧危害：一是静默继承已有 TCC 授权（零弹窗），二是主动触发挂名可信应用的原生 TCC 诱导弹窗（Prompt Spoofing），极大提高受害者点击“允许”的概率。
- 推动安全检测从“只看弹窗文案”升级为“校验触发 TCC 请求的完整进程树、环境变量与命令行参数”。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：盘点并审计终端已安装应用的 Electron Fuses（`RunAsNode`、`EnableNodeCliInspectArguments`）及 `com.apple.security.get-task-allow` 签名权限，对高危旧版应用推送升级。
- **HSDR（端侧运行时行为审计）**：基于 Endpoint Security（ESF）监控带异常环境变量（`ELECTRON_RUN_AS_NODE=1`、`DYLD_*`）或非常规 `-e` 解释器参数启动的签名应用子进程，并在其触发 `tccd` 权限请求时实时拦截。
- **page-tagger（界面与话术语义识别）**：结合窗口归属与触发链上下文对 macOS 原生 TCC 授权弹窗进行异常标注，当弹窗宿主由非常规父进程（如临时目录脚本/终端）拉起时高亮伪造风险。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在用户点击 TCC 弹窗“允许”前自动核验请求进程的父进程链与启动参数，若检测到借壳伪造立即弹窗警示“该权限请求实际由外部脚本借壳触发，建议拒绝”。

## 5. 一手验证来源

- [CERT.PL — macOS TCC Bypass Research (Bundled Interpreters, RunAsNode & Prompt Spoofing)](https://cert.pl/en/posts/2025/08/tcc-bypass/)（收录日期：2026-12-08）
