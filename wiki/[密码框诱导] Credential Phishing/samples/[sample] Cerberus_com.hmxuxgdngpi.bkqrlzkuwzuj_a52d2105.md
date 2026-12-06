---
sha256: a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a
family: "Cerberus"
package: "com.hmxuxgdngpi.bkqrlzkuwzuj"
app_name: "Google Update"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-02-11 02:21:10"
analyzed_at: 2026-12-03
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a52d2105d680d029\\a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\03_未跑通_仅静态审计\\Cerberus__a52d2105d6"
sample_on_disk: true
---

# [样本剖析] Cerberus / com.hmxuxgdngpi.bkqrlzkuwzuj（`a52d2105d680`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a52d2105d680d029/a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a52d2105d680d029\a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.apk`)
> - 加密归档包：[a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Cerberus__a52d2105d6](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/03_%E6%9C%AA%E8%B7%91%E9%80%9A_%E4%BB%85%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1/Cerberus__a52d2105d6) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Cerberus__a52d2105d6`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a/](https://bazaar.abuse.ch/sample/a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a/)
- **基础元数据**：文件名 `a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.apk` | 体积 `2,408,259` B | 标签 `Alien, apk, Cerberus, signed` | 首次捕获 `2025-02-11 02:21:10`
- **包结构与壳层特征**：应用名 `Google Update` | `minSdk=20` / `targetSdk=27` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 17 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.hmxuxgdngpi.bkqrlzkuwzuj.JNGEnk`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.trohtcf`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.fwsgwryfuyi`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.OzGUhRlf`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.oPiZdfH`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.ludsohsh`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.aftamzufdzbu`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.lqyouft`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.krizifujrzi`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.YLolIBFD`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.ojcomwiecr`

### Services（前 10 个）
- `com.hmxuxgdngpi.bkqrlzkuwzuj.AZGBWMwlKYfy`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.iTGMvHCfT`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.sbClLFgFwc`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.VIKwBDUOW`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.DgrfqKcu`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.lMRsnYoHNo`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.LNyPtv`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.pAfhNm`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.ygbdaouxf`
- `com.hmxuxgdngpi.bkqrlzkuwzuj.zWPzgfI`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, pin, otp, mnemonic, loan`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
