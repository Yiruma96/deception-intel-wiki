---
sha256: 2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa
family: "Hook"
package: "p31e2586d.p0e6e1473.pca88ca83"
app_name: "Sicurezza APP"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-05-27 08:56:44"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2b332adf4e52168c\\2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.zip"
sample_on_disk: true
---

# [样本剖析] Hook / p31e2586d.p0e6e1473.pca88ca83（`2b332adf4e52`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2b332adf4e52168c/2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2b332adf4e52168c\2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.apk`)
> - 加密归档包：[2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa/](https://bazaar.abuse.ch/sample/2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa/)
- **基础元数据**：文件名 `ce361748bed2a8cb5e023eccb1736a17.apk` | 体积 `23,340,828` B | 标签 `apk, hook, signed, Spy-Agent-DUD` | 首次捕获 `2025-05-27 08:56:44`
- **包结构与壳层特征**：应用名 `Sicurezza APP` | `minSdk=28` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 20 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`res/xml/accessibility_service_description.xml`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `p31e2586d.p0e6e1473.pca88ca83.peb24d4a3`
- `p31e2586d.p0e6e1473.pca88ca83.pe3f1ee8f`
- `p31e2586d.p0e6e1473.pca88ca83.peb8326e9`
- `p31e2586d.p0e6e1473.pca88ca83.pb6fe4b38`
- `p31e2586d.p0e6e1473.pca88ca83.pe5d6af1a`
- `p31e2586d.p0e6e1473.pca88ca83.p1c831545`
- `p31e2586d.p0e6e1473.pca88ca83.p6cb6535c`

### Services（前 10 个）
- `p31e2586d.p0e6e1473.pca88ca83.p7a0ef209`
- `p31e2586d.p0e6e1473.pca88ca83.p4245a391`
- `p31e2586d.p0e6e1473.pca88ca83.pdc90e637`
- `p31e2586d.p0e6e1473.pca88ca83.p4c1a2400`
- `p31e2586d.p0e6e1473.pca88ca83.p216456e4`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, password, 密码, pin, cvv, otp, install, overlay, chrome, security, verify, bank, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `2b332adf4e52168cbd2e76866165a5c6f421d15b5778d44f78f0d86c4c26b9fa.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
