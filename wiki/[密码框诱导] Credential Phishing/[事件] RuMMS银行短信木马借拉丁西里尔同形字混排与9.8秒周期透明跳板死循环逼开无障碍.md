---
title: "[事件] RuMMS银行短信木马借拉丁西里尔同形字混排与9.8秒周期透明跳板死循环逼开无障碍"
type: case-study
category: 密码框诱导
tags: [密码框诱导, Android, A1无障碍诱导, RuMMS, 拉丁西里尔同形字混排, 透明跳板Activity, 9.8秒死循环强跳, 短信银行钓鱼, 俄语假系统故障]
date_updated: 2026-12-06
---

# [事件] RuMMS 银行短信木马借拉丁西里尔同形字混排与 9.8 秒周期透明跳板死循环逼开无障碍

> **核心威胁画像**：**RuMMS**（Zscaler 与 FireEye 长期追踪的东欧/俄语区超大规模移动银行与短信窃密家族，MalRadar 池内达 516 枚变体）通过钓鱼彩信/短信链接诱导受害者侧载伪装成「MMS 彩信查看器（`MМS - Послaние`）」的恶意 APK。为了彻底击穿基于关键词匹配的端侧文本安全检测器，RuMMS 演化出一套极具特色的 **「拉丁 + 西里尔同形字逐词混排混淆 + 无界面全屏透明跳板 Activity + 973ms 线程轮询每 9.8 秒死循环强甩无障碍设置」** 组合打法：无论桌面图标名、系统无障碍服务名（`Oсновной процесc`，「主进程」）还是常驻前台通知与 Toast 故障恐吓话术，几乎每一个单词都刻意将西里尔字母 `о / а / е / с / р` 替换为字形完全一致的拉丁字母 `o / a / e / c / p`；一旦无障碍获权，立即隐藏桌面图标、监听银行客户端弹出凭据钓鱼页面并拦截全部短信 OTP 完成盗刷。

---

## 一、核心诱导与文本对抗链路

1. **钓鱼彩信外壳与零界面冷启动**：以 `MМS - Послaние`（混排拉丁 `M` 与西里尔 `М`）吸引受害者点击查看「未读彩信/照片」，启动 `Runner` 透明 Activity 后不渲染任何正常功能界面，后台常驻 `Application` 立即拉起前台通知服务 `Precedent` 与 `HandlerThread` 轮询线程。
2. **全链路拉丁-西里尔同形字混排（Homoglyph Evasion）**：
   - 将无障碍服务伪装为系统底层组件 **`Oсновной процесc`**（首字母拉丁 `O`、尾字母拉丁 `c`）；
   - 将前台常驻通知与 `LENGTH_LONG` Toast 故障文案全部做字符级混排（`Сиcтема не кoррeктнo рaбoтает, вaм неoбходимo включить дoступ к cтaтиcтикe для 'Oсновной процесc'`），人眼完全看作纯正俄语「系统运行异常，请为『主进程』开启统计访问权限」，而常规俄语关键词正则命中率直接归零。
3. **973ms 轮询 + 9.8 秒透明跳板死循环强跳**：后台线程每 `973ms` 检查无障碍开关状态，只要未开启且距上次跳转超过 `9,761ms`，立即拉起透明跳板 Activity `IdeologySword` 弹出混排 Toast 并强制 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 后自我 `finish()`；即使用户点 Deny 退回桌面，`+5.5s` 内便会再次被强行拖回系统无障碍设置页（真机实证 `RELAUNCHED_A11Y_SETTINGS`）。
4. **获权后自隐身与网银凭据/SMS 收割**：无障碍获权瞬间调用 `Precedent.b()` 禁用桌面组件隐身，依托 `READ_SMS / RECEIVE_SMS / SEND_SMS` 与全局窗口监听配合 C2 远控指令窃取俄语区网银账密与短信验证码。

---

## 二、检测与拦截要点（SG / HSDR / page-tagger / 3B Agent）

- **SG / page-tagger 必做预处理（Unicode Confusables Skeleton 归一化）**：对所有应用名、服务名、通知文本与 Toast 文案在送入规则/模型前必须执行 **UTS #39 跨脚本同形字检测与骨架归一化**；凡单个俄语/希腊语/拉丁语单词内部出现 **Latin + Cyrillic 跨脚本混排（Mixed-Script Token）**，直接作为极高置信度的对抗伪装强信号！
- **HSDR 高敏行为识别**：监控无界面透明 Activity 配合 `HandlerThread` 周期性（`~10s`）反复拉起 `ACTION_ACCESSIBILITY_SETTINGS` 的强迫重跳循环（`RELAUNCHED_A11Y_SETTINGS`）。

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] RuMMS_ru.sailor.energy_3814d170.md`](./samples/%5Bsample%5D%20RuMMS_ru.sailor.energy_3814d170.md) — **全明文源码 + 真机动态 UTG 双证样本**（`ru.sailor.energy` / `MМS - Послaние` → `Oсновной процесc`，逐字符实证拉丁-西里尔同形字混排、`973ms/9761ms` 轮询透明跳板 `IdeologySword` 及真机拒权 `+5.5s` 自动重拉无障碍设置）
- [RuMMS (`com.tower.revolution` / `22b04368`) — 19KB极简同形字Фoтo伪装+908ms线程轮询与10秒俄语假系统故障直跳实测逆向](samples/[sample]%20RuMMS_Foto_Homoglyph_22b04368.md)
- [[[sample] RuMMS_HomoglyphMainProc_1596644c]] — 真机 UTG 实测 RuMMS 样本，在应用名 `'СМC - Сooбщeниe'` 与无障碍服务名 `'Оcновной прoцесc'`（主进程）中刻意混排拉丁 `c`/`o` 与西里尔字母，全程无说明页、无取消钮，以 10 秒轮询静默重跳无障碍页并用俄语 `статистике`（统计）曲解高危无障碍权限。
- [[[sample] RuMMS_HomoglyphStatsAutoClick_3ba88974]] — 真机 UTG 实测 RuMMS 样本（`ru.shift.element`），在服务名 `Оcновнoй прoцeсс` 与提示词中混入拉丁 `c`/`o`/`a` 绕过正则检测，以“统计访问”避提“无障碍”，冷启动即退场转由后台 Runnable 每 10 秒强拉设置页，获权后自动点击确认并回退隐藏。
- [[[sample] RuMMS_962msPollHomoglyphProc_05c54c9c]] — 真机 UTG 实测 RuMMS 精确节拍样本（`ru.calendar.pen`，`'СMС - Пoсланиe'`），无可见主界面，靠 962ms 后台轮询每 9.77 秒弹出俄语系统异常 Toast 并强跳无障碍设置页诱开同形字服务 `'Систeмный прoцecc'`（系统进程），获权即自点确认。
- [[[sample] RuMMS_FinishHeadless900ms_5e1b0977]] — 真机 UTG 实测 RuMMS 变体（`com.difficult.alarm`，`'СМС - Соoбщeние'`），入口 Activity 启动立即 `finish()` 营造无界面假象，后台 `Application` 以 900ms 轮询每 10 秒强拉无障碍页逼开混排拉丁 `O`/`o`/`c` 的 `'Ocнoвнoй прoцecc'`。
