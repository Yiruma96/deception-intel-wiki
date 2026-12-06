---
sha256: 75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071
family: "KoSpy (APT37)"
package: "com.tool.updater"
app_name: "Software Update Utility"
track: 高危权限诱导
source: MalwareBazaar / Lookout
first_seen: "2025-03-14 10:19:25"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者从应用商店安装朝鲜 APT37 伪装成「Software Update Utility（소프트웨어 업데이트 도구）」的 KoSpy APK 后，前台被正常系统更新界面掩护降低警觉，后台经 Firebase Firestore 拉取二阶段无障碍与窃密插件并支持动态推送韩/英双语诱导提示。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\75d9353c8fd8f0f8\\75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.zip"
sample_on_disk: true
---

# [深度样本剖析] KoSpy（朝鲜 APT37） / Software Update Utility（`com.tool.updater` · `75d9353c8fd8` · 商店白壳掩护 × Firebase 两阶段动态加载实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/75d9353c8fd8f0f8/75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\75d9353c8fd8f0f8\75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.apk`)
> - 加密归档包：[75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：朝鲜 APT37（ScarCruft）将间谍软件 `KoSpy` 伪装为韩/英双语系统工具 `Software Update Utility`（`소프트웨어 업데이트 도구`，`com.tool.updater`）上架 Google Play 与 APKPure；受害者安装打开后，界面正常展示“已安装应用列表 / 检查更新”并能跳转真实系统软件更新页以建立信任，同时后台在度过激活日期且通过反沙箱检测后，从 Firebase Firestore 拉取二阶段 C2 与可执行插件（含无障碍按键记录、截屏、录音与短信窃取）并按需向用户展示韩/英双语权限提示。

## 一、基础身份与 APT37 载荷指纹（实测在野 APK）

| 维度 | 实测逆向提取结果 | APT 战术意图 |
| :--- | :--- | :--- |
| **SHA-256** | `75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071`（[MalwareBazaar](https://bazaar.abuse.ch/sample/75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071/)） | Lookout 2025-03 披露的 APT37（关联 APT43）定向监控样本 |
| **包名 / 双语显示名** | `com.tool.updater` / 英文 `Software Update Utility` · 韩文 `소프트웨어 업데이트 도구`（`minSdk=26` / `targetSdk=31`） | 精准定向韩国与英语区目标（如涉朝研究员、记者、脱北者） |
| **一阶段极简权限面** | 仅申请 `REQUEST_INSTALL_PACKAGES`、`READ_EXTERNAL_STORAGE`、`RECEIVE_BOOT_COMPLETED`、`ACCESS_NETWORK_STATE` | 一阶段母体零无障碍/零短信权限，顺利通过 Google Play 静态审核！ |
| **实测 Firebase 云控配置 ID** | `google_app_id`: **`1:552019718209:android:fa3a6cbbce8998ea1596c0`** | 借合法 Firebase Firestore 托管加密的 `on/off` 开关与二阶段 C2 URL |
| **DEX 实测动态加载 API** | **`InMemoryDexClassLoader`**、`DexClassLoader`、`PackageInstaller$Session`、`findAccessibilityNodeInfosByText` | 内存动态加载远程插件模块，运行期按需拉起无障碍与监控功能 |

## 二、实测提取的双语掩护界面文案（提取自 `resources.arsc`）

本样本完整内置一套韩/英双语“系统软件更新检查器”前端掩护文案，打开后确实会列出设备已安装应用并打开系统设置中的软件更新页，使受害者长期不卸载：
- `app_name`: `Software Update Utility` / `소프트웨어 업데이트 도구`
- `check_update`: `Check Update` / `업데이트 체크`
- `update_available`: `Update Available` / `업데이트 가능`
- `update_unvailable`: `Update Not Available` / `업데이트 완료`
- `install_apps` / `system_apps`: `Install Apps`（`설치된 앱`）/ `System Apps`（`시스템 앱`）
- `install_version` / `last_updated`: `Installed Version`（`현재버전`）/ `Last Updated`（`갱신날짜`）

结合 Lookout 全文逆向核验：二阶段 C2 返回的 JSON `conf` 配置包中直接包含**云端下发的韩/英双语界面提示语（`messages to show the user in Korean and English`）**、插件下载 URL 及动态反射加载类名，实现“按目标定制诱骗文案 + 按需激活无障碍与窃密插件”。

## 三、端侧四阶段行为链（APT 隐蔽两阶段范式）

1. **官方商店/第三方市场过审投放**：以功能看似正常的 `Software Update Utility` 上架 Google Play / APKPure，辅以 YouTube 演示短视频增强真实感。
2. **真假混合前端脱敏**：冷启动不立即弹恶意索权，而是展示真实已安装应用清单与系统更新入口，同时核验“非模拟器”且“当前日期晚于硬编码激活日”。
3. **Firebase Firestore 遥开关激活**：请求 `google_app_id` 对应 Firebase 数据库解密获取二阶段 C2（如 `st0746[.]net`、`joinupvts[.]org`、`resolveissue[.]org`），上报包含硬件指纹、语言与已授权清单的 `pref` 报文。
4. **内存动态加载与权限诱导收割**：通过 `InMemoryDexClassLoader` / `PackageInstaller$Session` 动态拉起监控插件并展示云端下发的韩/英引导消息，诱导开启无障碍键盘记录、截屏、录音、通话/短信及本地文件采集，AES 加密回传。

## 四、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **针对 APT“干净白壳 + 延迟云控激活”盲区**：安装时纯静态分析看不到二阶段载荷；必须依靠 **常驻 SG + HSDR 运行期行为链**锁定「工具类系统更新伪装 App（`com.tool.updater`）在安装数日后通过 `InMemoryDexClassLoader` / `DexClassLoader` 动态加载外部 DEX 并突然触发 `PackageInstaller$Session` 或系统无障碍/录屏引导」。
- **与同家族强迫变体联动识别**：对比同日捕获的 `KoSpy` 另一实测包 `com.kakao.update`（`3ca78cec`，直弹假权限阻塞窗），可见 APT37 会依据投放渠道（商店审核 vs. 鱼叉侧载）灵活切换「白壳延迟加载」与「直接假窗口索权」两种界面诱骗策略。
