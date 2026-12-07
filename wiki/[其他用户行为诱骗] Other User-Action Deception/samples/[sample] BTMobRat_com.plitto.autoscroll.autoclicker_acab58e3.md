---
sha256: acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e
family: "BTMobRat"
package: "com.plitto.autoscroll.autoclicker"
app_name: "сіⲛе тѵ"
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2026-12-02 06:34:53"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\acab58e34b52853c\\\\acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["apk_installer_stub", "vpn_service_permission"]
coercion_mechanisms: ["side_load_install_prompt"]
evasion_techniques: ["two_stage_payload", "tiny_stub_dex"]
solvable_layers: ["3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] BTMobRat / com.plitto.autoscroll.autoclicker（`acab58e34b52`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/acab58e34b52853c/acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\acab58e34b52853c\acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.apk`)
> - 加密归档包：[acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.zip`，密码 `infected`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e/](https://bazaar.abuse.ch/sample/acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e/)
- **基础元数据**：文件名 `CineTv23_stage1_acab58e34b52.apk` | 体积 `15,581,522` B | 标签 `apk, Banker, BR, BTMOB, BTMobRat, RAT, signed` | 首次捕获 `2026-12-02 06:34:53`
- **包结构与壳层特征**：应用名 `сіⲛе тѵ` | `minSdk=25` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 7 项权限）
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.plitto.autoscroll.autoclicker.MainActivity`

### Services（前 10 个）
- `com.plitto.autoscroll.autoclicker.InstallActivity`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, pin, overlay, security`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 与 idx0 结构相同，全包没有任何登录或密码相关的 UI 文本命中，因此 SG 没有可判定的文本面。
- **落盘二进制精确校验**：`SHA-256 = acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//acab58e34b52853c//acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.apk)

**实证复核摘要**：同族一阶段安装器（单个 dex 仅 5,160 字节），实测权限面中没有无障碍服务、没有 UI 密码框或回连地址；行为面只能依据 manifest 与极小的桩 dex 推断，静态深度属于元数据加行为边界。

**本地磁盘实测证据锚点**：
- APK 为 15,581,522 字节、350 个条目、单个 dex 5,160 字节，与 idx0 的结构几乎一致。
- 权限包含 REQUEST_INSTALL_PACKAGES 与 BIND_VPN_SERVICE，未见 BIND_ACCESSIBILITY_SERVICE，ui_pwd_hits 与 urls 均为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将该样本归入密码框诱导，但 ground_truth 中没有 BIND_ACCESSIBILITY_SERVICE，ui_pwd_hits 为空，也没有 URL 与 HTML，因此覆盖层或假登录框无法验证。
- 该包与 idx0 高度同构（350 个条目、单个 5,160 字节 dex、权限集几乎一致），但 MD 未标注批内同源或重复关系。
<!-- CLAUDE_AUDIT_END -->
