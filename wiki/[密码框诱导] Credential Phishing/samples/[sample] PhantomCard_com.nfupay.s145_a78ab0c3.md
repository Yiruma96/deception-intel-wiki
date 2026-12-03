---
sha256: a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f
family: "PhantomCard"
package: "com.nfupay.s145"
app_name: "Proteção Cartões"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2025-07-29 15:44:25"
analyzed_at: 2026-12-03
---

# [样本剖析] PhantomCard / com.nfupay.s145（`a78ab0c38fc9`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f/](https://bazaar.abuse.ch/sample/a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f/)
- **基础元数据**：文件名 `a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f` | 体积 `2,267,649` B | 标签 `154-205-156-112, apk, CardSecurity, nfupay, phantomcard` | 首次捕获 `2025-07-29 15:44:25`
- **包结构与壳层特征**：应用名 `Proteção Cartões` | `minSdk=25` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 12 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.NFC`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `nfc.share.nfcshare.MainActivity`
- `nfc.share.nfcshare.HelpActivity`
- `nfc.share.nfcshare.TopicInputActivity`
- `nfc.share.nfcshare.SettingsActivity`

### Services（前 10 个）
- `nfc.share.nfcshare.service.EmulationService`
- `org.eclipse.paho.android.service.MqttService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://154.205.156.112//api/user_logout`
- `http://154.205.156.112//baxi/b/?step=`
- `http://154.205.156.112//baxi/b/?step=cartao-aproximado`
- `http://154.205.156.112/api/user_config`
- `http://www.slf4j.org/codes.html`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, 密码, pin, otp, seed, install, overlay, security, verify, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
