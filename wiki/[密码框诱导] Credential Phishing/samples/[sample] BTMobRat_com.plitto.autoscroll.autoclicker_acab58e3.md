---
sha256: acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e
family: "BTMobRat"
package: "com.plitto.autoscroll.autoclicker"
app_name: "сіⲛе тѵ"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-12-02 06:34:53"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\acab58e34b52853c\\acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\acab58e34b52853ccda69c905a9c8509f9bf8bf73540e3851abd304314ccc99e.zip"
sample_on_disk: true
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
