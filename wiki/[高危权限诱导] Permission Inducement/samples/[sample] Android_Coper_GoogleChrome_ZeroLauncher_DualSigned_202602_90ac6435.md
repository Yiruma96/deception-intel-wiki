---
title: "Android 2026-02 Coper 仿 Google Chrome（零桌面图标 + 39 权限三高危组件 + Debug/NP 双重签名实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Coper"
sha256: 90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255
first_seen: "2026-02-03"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\90ac64358498e62a\\90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.zip"
attack_surface: ["native_library_loading", "hidden_launcher_persistence"]
coercion_mechanisms: ["fake_chrome_update_lure", "brand_impersonation"]
evasion_techniques: ["native_payload_hiding", "minimal_apk_stub"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2026-02 Coper 仿 Google Chrome（零桌面图标 + 39 权限三高危组件 + Debug/NP 双重签名实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255` |
| **原始交付文件名 / 归档** | `e2a3c87_foto_9W` |
| **归属家族 / 赛道** | `Coper` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-02-03`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,172,703` 字节 |
| **本地落盘路径（永久留存）** | [90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/90ac64358498e62a/90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.apk) |
| **本地归档路径** | [90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.zip) |
| **父级事件档案** | [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |

## 2. 核心发现摘要

2026-02-03 捕获的拉美/欧洲银行木马 `Coper` 高隐匿实样（`pkg=com.selfwoodk`，伪装 `Google Chrome`，`targetSdk=33`，39 项权限）。样本 Manifest 同步声明 **`a11y=1 + admin=1 + notif=1`** 三大权限且 **`launcher_activities=0`**（安装后不生成常规桌面图标以防卸载），并携带 **`Android Debug` + 南京 `CN=np`** 双重签名证书与重度加壳外壳（静态明文 DEX 行为命中为 0）。

## 3. 逆向与静态结构实证

- 零桌面图标 + 三重权限控制：39 项权限覆盖无障碍、设备管理与通知监听（同时截获银行 App 推送 OTP 与执行覆盖层攻击），却刻意移除 `CATEGORY_LAUNCHER` 入口实现安装即隐身。
- 双证书签名链铁证：APK 证书链同时包含 `CN=Android Debug` 与 `CN=np, L=南京, ST=江苏, C=中国`，连同 Wave 30 `dbcf1e78` 与同日变种 `bae41a16` 证实该 `Coper` 运营团伙固定采用 Debug 编译后叠加 NP Manager 二次重签的工作流。
- 极度压缩资源与加壳：ARSC 仅剩单字符键 `a -> Google Chrome`，主 DEX 经加壳保护（静态 `dex_hits=0`），完全依赖壳解密后动态执行。

## 4. 完整诱导与攻击链还原

以“Google Chrome 安全更新”诱导侧载 -> 由前置投放器或首次安装打开激活无障碍、设备管理与通知监听 -> 无桌面图标驻留后台 -> 动态解密银行目标清单实施覆盖层盗号与 OTP 拦截。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-DeviceAdmin-Persistence`, `Android-Notification-Listener`
- **诱导心理机制**：`fake-google-chrome-update-lure`, `hidden-zero-launcher-persistence`
- **对抗逃逸特征**：`zero-launcher-activity-hiding`, `dual-cert-debug-plus-nanjing-np`, `heavy-packer-stub-dex`, `single-char-arsc-key`
- **分层落地判定**：`SG` 针对“品牌名 `Google Chrome` + 非 Google 包名 + `Android Debug`/`CN=np` 证书 + `launchers=0` + `a11y+admin+notif`”五联强特征直接零漏报判黑（完全不受主 DEX 加壳影响）；`HSDR` 在运行期阻断壳解密后拉起的无障碍自动点击与通知窃听；`page-tagger` 与 `3B-Agent` 联合兜底。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 清单与 UI 文案均未落地产出，SG 无可判文本，不能诚实认定其可解。
- **落盘二进制精确校验**：`SHA-256 = 90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/90ac64358498e62a/90ac64358498e62a5718e92d9ede7c7e0fb30aa39c6cc94d4ac38010208cc255.apk)

**实证复核摘要**：同类 Coper 样本（libSxnHDX.so 覆盖四 ABI、单 dex、约 1.17MB）清单未能产出，“零桌面图标/39 权限”无法复核，且无无障碍服务声明；静态边界下应按 zero-a11y dropper 处理。

**本地磁盘实测证据锚点**：
- 实测 19 条目、单 classes.dex 与四 ABI libSxnHDX.so，META-INF 仅 ANDROIDD.RSA，APK 解析因压缩方法不支持而中断
- ground_truth 无权限清单、a11y 命中与 total_dex_bytes 字段，零桌面图标与权限膨胀均不可复核

**自查纠偏记录（较旧版报告修正项）**：
- APK 解析失败且 manifest_permissions、a11y_and_perm_hits 缺失，MD 的“39 权限三高危组件/无障碍/通知监听”声明无实测支撑
- cert_files 仅 ANDROIDD.RSA，双签名与南京 NP 说法仅 MD 单方陈述；单字符 ARSC 混淆亦未见 ground_truth 字段复核
<!-- CLAUDE_AUDIT_END -->
