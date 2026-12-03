---
sha256: a52d2105d680d029f9cc5c9c77f639e47ae520e41ce7294bbad77b8f2931796a
family: "Cerberus"
package: "com.hmxuxgdngpi.bkqrlzkuwzuj"
app_name: "Google Update"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-02-11 02:21:10"
analyzed_at: 2026-12-03
---

# [样本剖析] Cerberus / com.hmxuxgdngpi.bkqrlzkuwzuj（`a52d2105d680`）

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
