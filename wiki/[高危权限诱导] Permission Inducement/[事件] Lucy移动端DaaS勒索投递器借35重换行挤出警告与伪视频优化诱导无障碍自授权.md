---
title: "[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权"
type: case-study
category: 高危权限诱导
tags: [高危权限诱导, Android, A1无障碍诱导, Lucy, 移动端DaaS, 换行符挤出警告, 假视频优化, 拒权死循环, 勒索投递]
date_updated: 2026-12-06
---

# [事件] Lucy 移动端 DaaS 勒索投递器借 35 重换行挤出警告与伪视频优化诱导无障碍自授权

> **核心威胁画像**：**Lucy**（Check Point 2020 年深度曝光的移动端恶意软件即服务 / DaaS 投递与勒索框架）专门以「免费成人/流媒体视频播放器（`Video Player`）」为诱饵，通过社交软件和网页投递侧载 APK。其最标志性的界面对抗手法包括：**① 冷启动瞬间自禁用桌面图标并转交 `JobScheduler` 延迟唤醒**；**② 弹出不可取消的俄/英语「必须开启 `Android Video Optimization`（视频流优化）才能继续播放」单按钮弹窗并在拒权后无限死循环重弹**；**③ 在无障碍服务 `android:label` 末尾疯狂填充 35 个以上换行符与末尾句点，配合 500 字符的「开源播放器优势」良性长文 `android:description`，从视觉与语义双维度把系统原生高危权限警告挤出屏幕可视区**；获权后利用无障碍自动点击放行 `SYSTEM_ALERT_WINDOW` 与高危权限，进而静默下载安装二阶段勒索或银行窃密木马并加密本机文件、伪造 FBI/执法勒索锁屏。

---

## 一、核心 UI 诱导行为链与对抗特征

1. **视频播放刚需劫持**：以 `Video Player` 身份在冷启动后故意不提供任何真实播放功能，先调用 `setComponentEnabledSetting(..., COMPONENT_DISABLED)` 隐藏桌面入口，再经 5 秒 `JobScheduler` 延迟拉起透明弹窗承载 Activity，借「视频流优化未开启」阻断观看预期。
2. **不可取消单按钮死循环**：`AlertDialog` 硬编码 `setCancelable(false)` 且仅配置唯一正向按钮 `OK`，监听 `onActivityResult` 与 `CLOSE_SYSTEM_DIALOGS`，只要无障碍服务标志 `b == false`，无论用户按 Back 或从设置页返回，都会立刻重弹同一弹窗直至屈服。
3. **35 重换行符 + 良性长文视觉挤出（Warning Push-Off）**：将系统无障碍服务名称设为 `"Android Video Optimization \n\n\n...(35+换行)..."`，叠加介绍开源播放器免授权费的大段无关英文废话，利用移动端弹窗有限的视口高度将 Android 原生「可读取屏幕内容并代为操作」风险警告直接顶出首屏视野。
4. **获权后静默自授与 DaaS 载荷落地**：一旦无障碍连接成功，立即自动销毁诱导框并遍历系统节点点击 `ALLOW` / `OK` 自动放行悬浮窗与未知来源安装权限，完成无感勒索加密或金融载荷部署。

---

## 二、检测与拦截要点（SG / HSDR / page-tagger / 3B Agent）

- **SG 静态图谱**：直接对 `AccessibilityService` 的 `android:label` 与 `android:description` 执行换行符计数与异常长度检查；凡服务标签含 `≥ 3` 个连续 `\n` 或长度超常且伴随冷启动自禁用桌面图标，100% 零误报判黑。
- **HSDR 高敏行为识别**：检测 `setComponentEnabledSetting(DISABLED)` 后通过 `JobScheduler` 延迟拉起不可取消单按钮弹窗跳转 `ACTION_ACCESSIBILITY_SETTINGS`，并在按 Back 拒权后 `≤ 2s` 内反复重建同一弹窗（`RELAUNCHED_LURE_DIALOG`）。
- **page-tagger / 3B Agent**：针对将「开启无障碍服务」包装成「视频流优化（`Android Video Optimization` / `потоковую оптимизацию видео`）」的视频类应用，在点击 `OK` 前即刻拦截并揭示其真实读屏/代点意图。

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] Lucy_gcoojdprtw_05bbe418.md`](./samples/%5Bsample%5D%20Lucy_gcoojdprtw_05bbe418.md) — **全明文源码 + 真机动态 UTG 双证样本**（`gcoojdprtw.tsqrstjtdi.crwrnqoqur` / `Video Player`，实证 35 重换行挤出标签、500 字开源播放器伪装描述、俄语不可取消弹窗与拒权后 `+2.0s/+5.5s/+10.5s` 无限重弹）
- [[[sample] Lucy_35NewlinesPushOffscreen_4c8f0810]] — 真机 UTG 实测 Lucy 投递器（数字混写包名 `co1m.andr53oid.gohpat`，桌面 `Video Player`），在无障碍标签 `Android Video Optimization` 后暴力填充约 **35 个连续换行符加句点**，在系统授权界面将 Android 安全警告文本物理挤出可视屏幕，并配合不可取消弹窗死循环与自藏图标完成强控。
- [[[sample] Lucy_57NewlinesLeftEdgeAutoClick_dac40ca7]] — 真机 UTG 实测 Lucy 高对抗样本（`Video Player`），在无障碍标签 `Android Video Optimization` 后暴力填充约 **57 个连续换行符加句点**将系统安全警示彻底顶出屏幕外，并配合长篇开源播放器论述掩护读屏/手势能力，获权瞬间拉起左缘悬浮遮罩并自动点击系统授权弹窗。
- [[[sample] Lucy_SVO30NewlinesFBIRansom_0a5a3178]] — 真机 UTG 实测 Lucy 勒索投递器（`Video Player`），以开启 `Streaming Video Optimization (SVO)` 为借口循环弹窗并在无障碍标签后填 30 余行空行与句点挤出系统警示，获权后自动点击授予悬浮窗权限以锁定屏幕弹出假 FBI 罚款勒索页。
- [[[sample] Lucy_SVOJobSchedulerAutoOK_8f0befb9]] — 真机 UTG 实测 Lucy 变体（`Video Player`），冷启动自禁用桌面图标转借 `JobScheduler` 异步拉起 `ReqPerm` 不可取消弹窗，无障碍标签塞入约 40 个换行符挤出警告，获权后自动点击 `ALLOW/OK/DONE` 完成自授权并清空最近任务抹痕。
- [[[sample] Lucy_SVO5sDelayLeetspeak_a4224502]] — 真机 UTG 实测 Lucy 变体（数字混写 `co1m.andr53oid.gohpat` 与 `Admin53Activity`/`Mon53itor`），冷启动自藏图标后刻意延迟 5 秒经 `JobService` 弹出 SVO 不可取消窗并配 40 行空白换行挤出系统警示，同包内置假 FBI 与美国司法部勒索页面。
