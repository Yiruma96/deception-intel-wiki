# [sample] Windows 2026-10 FakeCaptcha 伪造网络优化服务与一次性自毁计划任务加载实样（96f7d97b）

* **攻击类型**：ClickFix 命令诱导 · 伪装运维优化脚本与阅后即焚计划任务脱离加载器
* **活跃时间与地区**：首次捕获日期 `2026-10-26`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：伪装网络性能优化服务的二阶段 PowerShell 脚本（原始交付名 `stage2.ps1`，文件大小 `2,734` 字节；头部注释声称 `Network Optimization Service v1.7.3`）；关联家族 `FakeCaptcha-OneShotTask-PS1`；释放临时脚本 `%TEMP%\NetOpt_ug3tue.ps1`、一次性自毁计划任务名 `OneShotwiv6pw`、持久化任务名 `NetOptimizergpwa`、安装目录 `%USERPROFILE%\dycwb2hoignv`、目标落地可执行体 `Outline.exe`；载荷下载端点 `hxxps://estyportl[.]com/g[.]php`；SHA-256 `96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-OneShotTask-PS1_96f7d97b54a2_96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-OneShotTask-PS1_96f7d97b54a2831d.ps1`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：FakeCaptcha 网页人机校验诱导运行入口命令

* **行为序列与强迫交互**：
  1. 受害者在被篡改站点遇到仿 Google reCAPTCHA 的假人机校验弹窗，被分步图文提示诱导打开系统运行框粘贴并运行入口命令，从而拉取二阶段脚本 `stage2.ps1`。
  2. 注：本单包实样为后续执行的二阶段脚本实体，前端网页诱骗弹窗未包含在本文件内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪造系统网络优化服务注释并写入临时子脚本

* **行为序列与强迫交互**：
  1. `stage2.ps1` 以伪装成网络性能优化工具的注释头开篇，降低管理员或静态评审疑虑，并将预先构造好的内层下载与驻留脚本写入临时目录文件 `NetOpt_ug3tue.ps1`。
* **真实诱骗原话 / 界面文案**：

> **【伪造网络优化服务脚本注释文案】**
> * `"# Network Optimization Service v1.7.3"`（“# 网络优化服务 v1.7.3”）
> * `"# Applies network performance optimizations"`（“# 应用网络性能优化配置”）

#### 阶段 3：创建即运行并立即删除一次性计划任务割裂进程树

* **行为序列与强迫交互**：
  1. 外层脚本注册一次性计划任务 `OneShotwiv6pw`，以无窗口且绕过执行策略的方式拉起临时脚本 `NetOpt_ug3tue.ps1`。
  2. 在触发任务执行并短暂等待 3 秒后，脚本随即强制删除该计划任务，利用任务调度服务作为跳板切断原始终端/运行框父子进程血缘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：延时绕过代理下载压缩包并注册持久化启动 Outline.exe

* **行为序列与强迫交互**：
  1. 脱离父进程后的子脚本先休眠 20 秒以规避短期行为沙箱检测，随后清空下载器默认代理配置并强制启用 TLS 1.2，从远端地址拉取随机命名的压缩归档。
  2. 脚本重建用户目录 `%USERPROFILE%\dycwb2hoignv` 解压内容并删除压缩包，最后检测并注册交互式登录计划任务 `NetOptimizergpwa` 持久化拉起目标程序 `Outline.exe`（若任务注册失败则直接隐藏窗口启动）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一次性“阅后即焚”计划任务进程链脱离**：
  * 脚本通过连续的计划任务创建、立即运行、短延时等待与强制删除组合操作，使真正负责外连下载与落地的 PowerShell 实例托管于系统任务调度上下文中，显著增加进程血缘溯源难度。
* **合法运维文本伪装与沙箱/代理对抗**：
  * 全明文脚本伪装为网络性能调优脚本，并在内层采用 20 秒延时启动及置空客户端代理设置的方式，分别对抗时间受限沙箱与系统代理拦截策略。
* **防御判定要点**：针对“短生命周期（数秒内）新建即运行并删除的一次性计划任务启动隐藏 PowerShell + 置空系统代理配置后向非常规 PHP 接口拉取压缩包并释放非常规目录可执行体”的组合行为，应在计划任务审计与终端进程行为层直接拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e`）：[bazaar.abuse.ch/sample/96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e/](https://bazaar.abuse.ch/sample/96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e/)
  * 样本总库归档（原始加密归档）：[FakeCaptcha-OneShotTask-PS1_96f7d97b54a2_96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-OneShotTask-PS1_96f7d97b54a2_96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e.zip)
  * 样本总库归档（解包载荷）：[FakeCaptcha-OneShotTask-PS1_96f7d97b54a2831d.ps1](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-OneShotTask-PS1_96f7d97b54a2831d.ps1)
  * 调研语料本地路径：[96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/96f7d97b54a2831d/96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e.ps1)
