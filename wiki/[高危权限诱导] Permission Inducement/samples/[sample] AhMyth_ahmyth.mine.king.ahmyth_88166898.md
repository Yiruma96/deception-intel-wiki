---
sha256: 881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861
family: "AhMyth"
package: "ahmyth.mine.king.ahmyth"
app_name: "Google Play Service"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-11-16 10:55:51"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\881668984b395f28\\881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip"
sample_on_disk: true
---

# [样本剖析] AhMyth / ahmyth.mine.king.ahmyth（`881668984b39`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/881668984b395f28/881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\881668984b395f28\881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.apk`)
> - 加密归档包：[881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861/](https://bazaar.abuse.ch/sample/881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861/)
- **基础元数据**：文件名 `Ahmyth-aligned-debugSigned.apk` | 体积 `300,055` B | 标签 `AhMyth, apk, signed` | 首次捕获 `2026-11-16 10:55:51`
- **包结构与壳层特征**：应用名 `Google Play Service` | `minSdk=16` / `targetSdk=22` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 24 项权限）
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `ahmyth.mine.king.ahmyth.MainActivity`

### Services（前 10 个）
- `ahmyth.mine.king.ahmyth.MainService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://23.95.31.196:13467?model=`
- `https://play.google.com/store/apps`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`update, password, pin, seed, security, verify`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
