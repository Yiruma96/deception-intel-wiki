---
title: "[sample] WebLure_FakeZoomDropboxMSI_873011c1（2026-07 高仿Zoom 6.5.1高危安全补丁强制更新页2秒自动从合法Dropbox拉取恶意MSI）"
category: 高危权限诱导
platform: Web/Windows
family: FakeZoom-DropboxMSI
sha256: 873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66
first_seen: 2026-07-08
parent_event: "[[[事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\873011c181d00709\873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66.zip"
attack_surface: ["web_fake_software_update_lure", "legitimate_cloud_msi_drop"]
coercion_mechanisms: ["fake_zoom_6_5_1_critical_update_block", "2s_auto_download_progress_bar"]
evasion_techniques: ["legitimate_dropbox_dl1_msi_hosting", "meeting_join_urgency_coercion"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/Windows, 高危权限诱导, FakeZoom-DropboxMSI]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] WebLure_FakeZoomDropboxMSI_873011c1（2026-07 高仿Zoom 6.5.1高危安全补丁强制更新页2秒自动从合法Dropbox拉取恶意MSI）

> **一句话核心结论**：2026-07-08 捕获的 5.4 KB 高仿视频会议拦截页 `zoom-update.html`，谎称“当前 Zoom 版本过旧不支持安全连接、必须升级 6.5.1 补丁才能入会”，加载 2 秒后自动切换进度条并从合法 **Dropbox** 直链下载 `Zoomupdateinstaller.msi`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66` |
| 威胁家族 / 平台 / 日期 | **FakeZoom-DropboxMSI** / Web/Windows / `2026-07-08` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马]] |
| 原始文件名 / 体积 | `zoom-update.html` / `5,424` 字节 |
| 静态结构与脚本特征 | `redirect` |
| 页面标题 | `Zoom - Update Required` |
| 本地样本实体路径 | [873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/873011c181d00709/873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\873011c181d00709\873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66.html`) |
| 本地加密归档包（密码 `infected`） | [873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\873011c181d00709fdf66f32bb3cca0c5ff3147d00ef818fef72987a6773ea66.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **合法云盘直链规避下载域名拦截**：下载链接指向真实 Dropbox 分享直链 `hxxps://www[.]dropbox[.]com/scl/fi/a0hp9g4w2ddkb3ggnkivx/Zoomupdateinstaller.msi?rlkey=...&dl=1`；页面以“不更新无法入会”的会议紧迫感诱骗一键双击运行未签名 MSI。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | 辅助 |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_fake_software_update_lure`, `legitimate_cloud_msi_drop`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_zoom_6_5_1_critical_update_block`, `2s_auto_download_progress_bar`
- **对抗规避手法（`evasion_techniques`）**：`legitimate_dropbox_dl1_msi_hosting`, `meeting_join_urgency_coercion`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`
