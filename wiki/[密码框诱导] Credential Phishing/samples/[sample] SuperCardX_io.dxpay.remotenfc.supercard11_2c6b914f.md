---
sha256: 2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0
family: "SuperCardX"
package: "io.dxpay.remotenfc.supercard11"
app_name: "Verifica Carta"
track: 密码框诱导
source: MalwareBazaar
first_seen: "2026-01-29 15:26:53"
analyzed_at: 2026-12-03
---

# [样本剖析] SuperCardX / io.dxpay.remotenfc.supercard11（`2c6b914f9e27`）

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0/](https://bazaar.abuse.ch/sample/2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0/)
- **基础元数据**：文件名 `2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.apk` | 体积 `5,347,990` B | 标签 `38-47-213-197, apk, NFCShare, signed, SuperCardX` | 首次捕获 `2026-01-29 15:26:53`
- **包结构与壳层特征**：应用名 `Verifica Carta` | `minSdk=26` / `targetSdk=34` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 14 项权限）
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.NFC`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `io.dxpay.remotenfc.supercard.gui.LoginActivity`
- `io.dxpay.remotenfc.supercard.gui.PrivacyWebActivity`
- `com.journeyapps.barcodescanner.CaptureActivity`
- `io.dxpay.remotenfc.supercard.gui.ResetPasswordActivity`
- `io.dxpay.remotenfc.supercard.gui.MainActivity`
- `io.dxpay.remotenfc.supercard.gui.DeepLinkHandlerActivity`
- `io.dxpay.remotenfc.supercard.gui.RenewalActivity`

### Services（前 10 个）
- `io.dxpay.remotenfc.supercard.nfc.hce.ApduService`
- `io.dxpay.remotenfc.supercard.service.ShareService`
- `androidx.room.MultiInstanceInvalidationService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://localhost`
- `https://api.kingcardnfc.com/`
- `https://github.com/supabase-community/supabase-kt/wiki/Session-Saving`
- `https://issuetracker.google.com/issues/new?component=413107&template=1096568`
- `https://ktor.io/docs/faq.html`
- `https://ktor.io/docs/http-client-engines.html`
- `https://www.google.com`
- `https://www.slf4j.org/codes.html`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, 密码, pin, otp, 银行卡, usdt, trc20, wallet, seed, mnemonic, install, overlay, chrome, security, verify, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。
