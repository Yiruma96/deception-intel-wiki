---
sha256: 3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089
family: "Albiriox"
package: "com.nmz.nmz"
app_name: "TikTok 18+"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-12-10 12:55:51"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者安装伪装为 TikTok 18+ 的 Albiriox APK 后，在无障碍设置页被「An inspection is in progress, please do not turn off.」伪安全巡检话术误导开启并保持无障碍权限，随后遭遇德/英双语「Enter password for %1$s」假密码弹窗窃密。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\3269a0116ce0915a\\\\3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Albiriox安卓MaaS银行木马仿冒Google Play零售商下载页诱装覆盖超四百家金融应用.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Albiriox安卓MaaS银行木马仿冒Google Play零售商下载页诱装覆盖超四百家金融应用.md"
deception_subtype: android_accessibility_abuse
attack_surface: ["android-banking-trojan", "fake-tiktok-app"]
coercion_mechanisms: ["accessibility-inspection-lure", "fake-password-prompt"]
evasion_techniques: ["obfuscated-asset-tree", "randomized-directory-names"]
solvable_layers: ["SG", "HSDR"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [深度样本剖析] Albiriox / `com.nmz.nmz`（`3269a0116ce0` · 2025-12 实测）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3269a0116ce0915a/3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3269a0116ce0915a\3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.apk`)
> - 加密归档包：[3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者侧载伪装成 `TikTok 18+` 的 `Albiriox` 样本（`com.nmz.nmz`）后，在系统无障碍详情页看到伪装系统安全检测的描述原话 `"An inspection is in progress, please do not turn off."` 而误开并放弃关闭无障碍权限，随后在目标应用前被弹出 `"Enter password for %1$s"` 假密码输入框窃取凭据。

## 一、样本基础指纹与反解包对抗

- **SHA-256**：`3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089`（[MalwareBazaar](https://bazaar.abuse.ch/sample/3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089/)）
- **原始文件名 / 包名 / 应用名**：`dexopt.sssgf.apk` | `com.nmz.nmz` | `TikTok 18+`（`minSdk=26` / `targetSdk=33`）
- **注册无障碍服务**：`com.nmz.nmz.AccessService`（绑定 `res/xml/accessibility_service_config.xml`）
- **极端路径混淆对抗**：`assets/` 中构造长达 1,000+ 字符、混杂西里尔与不可打印字节的嵌套目录名（`assets/xrciqcyspgЫ¦Ы–.../faq.html`），故意触发 Windows `MAX_PATH` 报错与常规反编译工具解包崩溃，同时塞入大量合法壁纸/前端 JS 资产（`toastify.js`、`1695.js`）稀释静态分类特征。

## 二、实测逐字诱骗话术原话（提取自 `resources.arsc` 与 `res/xml/`）

1. **无障碍服务系统详情页防关闭恐吓原话（`accessibility_service_description`）**：
   > `"An inspection is in progress, please do not turn off."`
   - **心理机制解析**：利用系统无障碍开关页直接渲染 `android:description` 的特性，将“视频娱乐软件申请全屏控机权限”偷换为“系统正在进行安全巡检，切勿关闭”，既诱导首次开启，又在受害者起疑查看设置时恐吓其不敢手动关停。
2. **多语种凭据钓鱼弹窗模板（`enter_password_for`）**：
   > - 英语默认：`Enter password for %1$s`
   > - 德语定向（`de`）：`Passwort eingeben für %1$s`
   - 动态拼接前台目标银行或钱包名称 `%1$s`，结合无障碍前台包名监控实现定向覆盖层密码框窃密。

## 三、端侧行为链与配置剖析

```xml
<accessibility-service
    android:description="@7F12001B /* An inspection is in progress, please do not turn off. */"
    android:settingsActivity=".MainActivity"
    android:accessibilityEventTypes="0xFFFFFFFF"
    android:accessibilityFeedbackType="0x00000010"
    android:notificationTimeout="100" />
```
- **核心诱导链**：成人/擦边短视频诱饵（`TikTok 18+`）降低安全防备 → 引导进入无障碍页，借助“正在巡检请勿关闭”的系统口吻话术完成 L1/L2 授权 → 后台拉起云控加壳载荷（DEX 主逻辑经加密隐藏，导致纯静态 DEX API 扫描命中为 0，印证必须靠运行期 UTG/行为链拦截） → 针对德语/英语区银行弹出 `"Passwort eingeben für %1$s"` 假密码框并回传凭据。

## 四、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **文不对题检测（App 品类 × 无障碍描述语义冲突）**：娱乐视频类伪装名（`TikTok 18+`）对应的 `android:description` 却自称 `"An inspection is in progress, please do not turn off."`（冒充系统巡检并禁止用户关闭），`page-tagger` 在系统无障碍详情页即可直接高置信检出“身份冒充 + 恐吓阻断撤权”。
- **对抗加密壳静默盲区**：本样本静态 DEX 行为 API 扫描为 0（加壳/动态释放），必须依赖常驻 SG 监控「`TikTok 18+` 类非安全软件跳转无障碍设置 + 详情页展示安全巡检恐吓语」触发 3B Agent 实时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 据 MD 自检，样本内含可读的假密码弹窗文案 'Enter password for %1$s' 与无障碍巡检诱导文本，SG 的文本匹配规则可以命中；但本轮 ground_truth 节选被截断，未能逐项复核。
- **落盘二进制精确校验**：`SHA-256 = 3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//3269a0116ce0915a//3269a0116ce0915afdd32e8d87b05ae9f5c00fcf0a6729add39a6a87aaf30089.apk)

**实证复核摘要**：Albiriox 以 'TikTok 18+' 伪装分发；多 dex 与混淆 assets 的结构与其银行木马定位一致。MD 自检记录了无障碍设置页伪安全巡检诱导，以及德/英双语假密码弹窗；但受 ground_truth 截断限制，权限与 UI 证据仅达到静态元数据+行为边界。

**本地磁盘实测证据锚点**：
- APK 共 975 个条目、7 个 dex（classes.dex 与 classes2–7.dex），so_files 为空；工程规模与分包结构符合大型 Android 银行木马
- assets 下存在 assets/1695.js 以及大量由非 ASCII 随机字符拼接的深层目录名，资源树明显经过刻意混淆

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 节选在 html_assets 字段处被截断：a11y_and_perm_hits、manifest_permissions 与 urls 均未返回；因此无障碍诱导及假密码弹窗目前只能依据 MD 自检记录，无法逐项字节复核
<!-- CLAUDE_AUDIT_END -->
