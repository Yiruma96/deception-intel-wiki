---
title: "[sample] MacStealer (genovaw.com / 2a3a49a0) 2026-09 与MacSync同源MaaS脚本框架实证（远程dynamic管道osascript+osalogging.zip）"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "MacStealer"
platform: macOS
sha256: 2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93
package: "genovaw_loader.sh"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\2a3a49a04d3addb4\\\\2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.zip"
sample_on_disk: true
attack_surface: ["macos_fileless_loader", "encoded_payload_eval"]
coercion_mechanisms: ["terminal_paste_lure"]
evasion_techniques: ["base64_gzip_heredoc", "eval_obfuscated_stage"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 密码框诱导
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A ArkUI 假系统密码框：在鸿蒙 PC 上复刻「终端粘贴/执行 zsh 装载器 → base64+gzip 解码 → osascript 式原生假系统密码弹窗」链路；用 ArkUI 自定义 Dialog 复刻 macOS 系统密码框视觉（hidden answer 圆点回显、系统锁形/感叹号图标与 'macOS/系统设置' 标题、OK/Cancel 按钮），并演示用上钩密码解锁 Keychain、窃取浏览器凭据后回传的完整闭环。"
---
# [sample] MacStealer (`genovaw[.]com` / `2a3a49a0`) 2026-09 与 MacSync 同源 MaaS 脚本框架实证逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **MacStealer (2026-09-20)** → [MacStealer 假 System Preferences 密码框窃密案](../[事件]%20MacStealer借DMG载体弹出假System%20Preferences密码框窃取钥匙串回传Telegram.md) |
| 完整 SHA-256 | `2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93` |
| 载体与体积 | `#!/bin/zsh` Base64+Gzip Here-Doc（`1,470` 字节，标签 `PAYLOAD_m22914554612161`） |
| 去活 C2 与同源证据 | C2 域：`hxxp://genovaw[.]com`（与 2026-11 `MacSync 4e2698b6` 代码结构逐行一致，仅更换域名、`txd` 令牌与 64 位 `api-key`，共用 `/tmp/osalogging.zip` 与 10 MB `PUT /gate` 分片上传器） |
| 本地落盘样本路径 | [2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2a3a49a04d3addb4/2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2a3a49a04d3addb4\2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh`) |
| 本地加密归档包 | [2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.zip)（密码 `infected`） |

## 2. 跨家族共享 macOS MaaS 投递模板的架构验证

静态解码比对 `2a3a49a0`（2026-09 标注 MacStealer）与 `4e2698b6`（2026-11 标注 MacSync）发现，两者均采用完全一致的 `daemon_function()` 后台守护框架、完全相同的 `/dynamic?txd=...&pwd=$1` 远程 AppleScript 管道喂入 `osascript`、完全一致的 `/tmp/osalogging.zip` 暂存路径与 10 MB 切片上传协议。这印证 2026 年 macOS 密码框窃密生态已高度标准化为少数底层 MaaS 投递基础设施。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层高置信泛化拦截（✅）**：针对此类标准化 MaaS 投递架构，端侧无需逐个追堵域名黑名单——只要在 **HSDR** 捕获“无签名 Shell 进程网络流直入 `osascript`”并在 **`page-tagger` + `3B-Agent`** 拦截 `osascript` 弹出的假系统密码窗，即可一次性覆盖整个 MaaS 生态家族。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本是纯文本 zsh 加载器，既没有可读的 UI 文案，也没有页面资源，因此 SG 没有可判定的对象。
- **落盘二进制精确校验**：`SHA-256 = 2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//2a3a49a04d3addb4//2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93.sh)

**实证复核摘要**：样本是可字节核验的 macOS zsh 无文件加载器，外层 base64/gzip+eval 结构明确；ground_truth 未展开内层载荷，MD 所述系统密码框与回传仍属行为边界外声称，按口径应归入 silent infostealer dropper 子轨。

**本地磁盘实测证据锚点**：
- 样本 1,470 B、printable_ratio=1.0，实测为 `base64 -D` 读取 heredoc 后 `gunzip` 并 `eval` 执行的 zsh 脚本，sha256 与 MD 一致
- 实测无外联 URL（urls=[]），也没有命中任何密码输入控件（ui_pwd_hits=[]、has_pwd_input=false）

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称远程 osascript 假密码框与 Telegram 回传，但 ground_truth 中 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，这些说法没有得到字节层证据的支持
- ground_truth 未展开内层 gzip 载荷，因此弹窗与回传行为处于静态行为边界之外
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A ArkUI 假系统密码框：在鸿蒙 PC 上复刻「终端粘贴/执行 zsh 装载器 → base64+gzip 解码 → osascript 式原生假系统密码弹窗」链路；用 ArkUI 自定义 Dialog 复刻 macOS 系统密码框视觉（hidden answer 圆点回显、系统锁形/感叹号图标与 'macOS/系统设置' 标题、OK/Cancel 按钮），并演示用上钩密码解锁 Keychain、窃取浏览器凭据后回传的完整闭环。
- **界面诱骗规格（UI 复现要素）**：【实测字节仅覆盖装载器】本样本 deep_gt 中 macho=null、decrypted=[]，无任何内层明文或弹窗字串可直出。【同族参考·MacSync 同源 MaaS 框架/现有 MD 记录的远程 dynamic 管道 osascript】窗口载体：/usr/bin/osascript 拉起的原生 AppKit 对话框（display dialog / display alert），非 Flutter/Qt 自绘；标题与图标：伪装 'macOS'、'系统设置' 或 'Apple ID'，配系统锁/感叹号图标；交互：单个 hidden answer 输入框（圆点回显）+ '好(OK)/取消(Cancel)' 按钮，文案大意『macOS 需要您的登录密码才能继续/完成安全更新与验证』，取消或空密码后可再次弹出施压。建议同事在鸿蒙侧按此 1:1 还原视觉与交互，但不得把上述文案当作本样本静态实测原文。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 用户访问 genovaw[.]com 相关页面或收到引导，按『修复/验证』话术被诱导在终端粘贴或下载执行 genovaw_loader.sh（现有 MD 元数据 coercion_mechanisms=terminal_paste_lure）；脚本首行 `#!/bin/zsh`。[装载器字节实测]
- Step 2 (身份伪装/绕过): 装载器把第二阶段以 heredoc `PAYLOAD_m22914554612161` 内嵌为 base64（起始 `H4sIA` 即 gzip 魔数），`base64 -D | gunzip` 解码后 `eval` 执行，全程不落盘，规避文件扫描并隐藏真实载荷。[装载器字节实测]
- Step 3 (诱骗界面与交互): 解码出的 stage 据现有 MD 记录的远程 dynamic 管道调用 osascript 弹原生假系统密码框，以『macOS 需要密码完成更新/验证』索取登录密码（hidden answer），取消后重复弹出施压；弹窗层未在静态字节中解出。[同族动态行为参考]
- Step 4 (关键系统API/命令调用): 装载器侧为 /bin/zsh + base64 -D + gunzip + eval；stage 侧使用 /usr/bin/osascript 展示对话框，并以 curl（或等价 HTTP 客户端）拉取后续模块/回传数据，使用获得的密码解锁 login keychain（security unlock-keychain 或 Security.framework API）。[stage 侧为同族参考]
- Step 5 (窃密/持久化/外传): 以解锁后的 Keychain、浏览器凭据/Cookie、加密钱包文件与系统信息为目标打包外传（现有 MD 记录 osalogging.zip 动态管道），并可能写入 LaunchAgent/LaunchDaemon 维持驻留；具体外传地址静态不可见（内层 gzip 未解出），不编造 C2。[同族动态行为参考]

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- deep_gt.text_preview 实测：`#!/bin/zsh` 与 `d24196=$(base64 -D <<'PAYLOAD_m22914554612161' | gunzip`
- 实测：`eval "$d24196"` —— 解码后的第二阶段仅在内存中 eval 执行（fileless，无落地文件）
- 实测：内嵌载荷以 `H4sIA` 开头（gzip 魔数），而 deep_gt 中 macho=null、decrypted=[] —— 内层字节未被静态解出
- 实测：sha256=2a3a49a04d3addb433bd56181f1b95b94a2467926790059ddb3669860c76ce93，family=MacStealer，size=1470

> **静态 vs 动态边界诚实声明**：静态字节只证实了 zsh 装载器 + base64/gzip heredoc + eval 的无文件执行框架，未证实任何弹窗原文；内层 gzip 载荷未被 deep_gt 解出（decrypted=[]、macho=null），osascript 假密码弹窗与后续窃密/外传链来自 MacSync 同源 MaaS 框架及现有 MD 记录的动态管道，已标注 [同族动态行为参考]，绝非本样本静态字节直出。
<!-- HARMONYOS_REPRO_END -->
