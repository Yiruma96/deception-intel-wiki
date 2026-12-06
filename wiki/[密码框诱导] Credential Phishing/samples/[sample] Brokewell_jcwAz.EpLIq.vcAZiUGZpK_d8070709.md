---
sha256: d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1
family: "Brokewell"
package: "jcwAz.EpLIq.vcAZiUGZpK"
app_name: "GοοgΙe Chrοme"
track: 密码框诱导
source: MalwareBazaar / ThreatFabric
first_seen: "2024-04"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者在被黑网站弹出的虚假 Google Chrome 更新提示页侧载混入希腊字母异形字的假应用「GοοgΙe Chrοme」后，被诱导开启无障碍权限，随后在银行/政务登录时遭覆盖层、WebView 会话 Cookie 转储与假锁屏 PIN 框窃密。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d807070973bde0d8\\d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.zip"
sample_on_disk: true
---

# [深度样本剖析] Brokewell / `GοοgΙe Chrοme`（`jcwAz.EpLIq.vcAZiUGZpK` · `d807070973bd` · 希腊字母异形字品牌混淆与 WebView Cookie 劫持实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d807070973bde0d8/d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d807070973bde0d8\d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.apk`)
> - 加密归档包：[d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者在仿冒浏览器更新页侧载安装了用希腊字母 `ο`/`Ι` 伪装成 **`GοοgΙe Chrοme`** 的 `Brokewell` 木马（`jcwAz.EpLIq.vcAZiUGZpK`），在“完成 Chrome 更新”引导下开启 `AccSrvc` 无障碍服务，随后遭遇伪造登录覆盖层、WebView `onPageFinished` 会话 Cookie 窃取及假锁屏 PIN 采集。

## 一、基础身份与 Unicode 异形字品牌混淆实证

| 维度 | 实测逆向提取结果 | 对抗含义 |
| :--- | :--- | :--- |
| **SHA-256** | `d807070973bde0d85f260950dc764e46a0ba486f62da3e62f3b229ca3ea322f1`（同批同源 Dropper：`48b2095d9f74` 仿意大利 `BNL` 银行；`00d35cf5af24` 仿奥地利政务 `ID Austria`） | 跨浏览器/银行/政务多诱饵工业化构建 |
| **包名 / 显示名** | `jcwAz.EpLIq.vcAZiUGZpK` / **`GοοgΙe Chrοme`**（`minSdk=26` / `targetSdk=33`） | 随机大小写包名 + **Unicode 混排欺骗** |
| **异形字符码位取证** | 实测检测 `scripts = ['GREEK', 'LATIN']`：将拉丁小写 `o` (`U+006F`) 替换为**希腊小写 Omicron `ο` (`U+03BF`)**，将拉丁小写 `l` (`U+006C`) 替换为**希腊大写 Iota `Ι` (`U+0399`)** | 人眼与正版 `Google Chrome` 几乎无法分辨，但直接绕过未做 Confusables 归一化的字符串规则与黑名单 |
| **签名证书（作者讽刺签名）** | `CN=NORTHKOREA, O=PYONGYANG, C=KP`（签发 `2024-04-12`） | `Baron Samedit` 出售的 Brokewell 标志性伪造自签证书 |
| **核心组件与原生库** | `AccessibilityService`：`com.brkwl.upstracking.AccSrvc`（`@7F130000`）；内置 `toybox-aarch64.so`、`toybox-armv7l.so` | 内嵌精简版 Linux 工具箱供远控阶段执行底层命令 |

## 二、DEX 实测 7 项端侧劫持 API 与四阶段攻击链

实测 DEX 确认包含 `dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`KeyguardManager`、`createScreenCaptureIntent`（`MediaProjection`）与 `createVirtualDisplay`。

1. **假 Chrome 更新落地页诱装**：通过被入侵网站或恶意广告展示高仿 Chrome 缺失关键更新弹窗，引导下载并借助 Brokewell Loader（会话式 Dropper，如 `48b2095d9f74` 仅极简权限释放主载荷）绕过 Android 13+ 受限设置。
2. **希腊异形字伪装名骗取无障碍**：在系统无障碍列表中以视觉等同于 `Google Chrome` 的 `'GοοgΙe Chrοme'` 展示，降低受害者对非系统服务的防备，诱导开启 `com.brkwl.upstracking.AccSrvc`。
3. **三线凭据收割（覆盖层 + WebView Cookie 转储 + 假锁屏 PIN）**：
   - 监听目标网银/政务（如 `BNL`、`ID Austria`）弹出仿冒 HTML 登录覆盖层；
   - 通过自控 WebView 加载真实金融站点，并在 `onPageFinished` 回调时直接导出登录态 Cookie 绕过部分 MFA；
   - 弹出高仿锁屏界面（`askLOCKPIN`）配合 `KeyguardManager` 窃取锁屏 PIN，结合 `MediaProjection + VirtualDisplay` 实现远程同机欺诈。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **强制文本骨架归一化（`page-tagger` & SG 预处理硬规则）**：对所有应用显示名（`app_name`）、无障碍标签与弹窗标题执行 **`NFKC + 剥离零宽字符(Cf) + Unicode TR39 Confusables 异形字映射`**；一旦发现「原始字符含拉丁与希腊/西里尔/科普特混排 + 归一化后撞车头部系统/浏览器/银行品牌（`Google Chrome` / `WhatsApp` / `银行名`）+ 非官方签名」，直接零误报拦截（正版软件绝不会在 `Google Chrome` 中混写希腊字母 `ο`/`Ι`）。
- **同源多伪装验证**：比对同批 `BNL` / `ID Austria` / `GοοgΙe Chrοme` 三份实测包，确认极简 Dropper + 无障碍主包的二段结构，HSDR 需对“新装浏览器/银行克隆包首次启动即跳无障碍设置”触发高敏阻断。
