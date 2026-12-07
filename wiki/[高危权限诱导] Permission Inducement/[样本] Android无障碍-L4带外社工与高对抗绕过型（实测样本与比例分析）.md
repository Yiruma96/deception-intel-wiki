---
title: "[样本] Android无障碍-L4带外社工与高对抗绕过型（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "Android"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "Android 418 实测 + 1,769 溯源 + 18 份公开情报互补"
share_summary: "静态动态盲区补齐：348 恶意中 147 款 (42.2%) 存在登录墙/断网/延迟触发，叠加 18 份带外诱骗情报（1,254 条实证话术）"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Android"
  - "比例基线"
---

# [样本] Android无障碍-L4带外社工与高对抗绕过型（实测样本与比例分析）

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. 类别定位与实采样本比例基线
- **所属样本体系**：Android 418 实测 + 1,769 溯源 + 18 份公开情报互补
- **核心占比摘要**：静态动态盲区补齐：348 恶意中 147 款 (42.2%) 存在登录墙/断网/延迟触发，叠加 18 份带外诱骗情报（1,254 条实证话术）

- **离线动态跑测覆盖盲区比例**：在 348 款实测恶意 APK 中，`131/348`（37.6%）直接复现无障碍页，**`147/348`（42.2%）** 跑出界面但因登录墙、需先点子功能、离线断网或加壳白屏未触达无障碍，`70/348`（20.1%）因老旧 SDK 安装失败或超时。
- **两阶段释放器轨道比例**：1,699 恶意溯源库中，`T2_Dropper_or_SettingsTrigger` 占 **`51/1,699`（3.0%）**，虽静态仅 `9.8%` 直接声明 `retrieveWindow`，但高达 **`86.3%`** 含受限设置跳转线索、**`56.9%`** 含覆盖层线索。
- **公开情报互补**：结合 18 份国内外公开涉诈案例提取去重实证话术 **1,254 条**，精准补齐电话带外指挥开启无障碍/屏幕共享/NFC 贴卡中继场景。

## 2. 典型诱导机制与端侧交互特征
结合境外电话/屏幕共享带外人工指挥（如“银联会议/中银会议/抖音会议”）、登录墙/邀请码门控、强加密壳与两阶段释放器（Dropper），使离线单次动态沙箱难以触达无障碍页面，需依赖端侧实时行为链与三源互补识别。

## 3. 代表家族静态特征统计（源自 1,769 溯源表）
| 恶意家族 | 1,699 溯源库样本数 | 占恶意总库比例 | `retrieveWindow` | `performGestures` | `restricted_settings` 线索 | `anti_removal` 线索 | 代表 SHA-256（前16位） |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **RuMMS** | 516 | 30.4% | 100.0% | 0.0% | 100.0% | 100.0% | `0029a714cf0aaffb...` |
| **Monokle** | 25 | 1.5% | 40.0% | 0.0% | 92.0% | 92.0% | `024beb6513d8fc73...` |
| **donot** | 18 | 1.1% | 100.0% | 0.0% | 100.0% | 0.0% | `0b5323a256a23ad5...` |
| **BankBot** | 12 | 0.7% | 91.7% | 25.0% | 66.7% | 58.3% | `3793cdf0ad01d609...` |
| **GodFather** | 11 | 0.6% | 81.8% | 81.8% | 36.4% | 18.2% | `0b72c22517fdefd4...` |
| **Copybara** | 7 | 0.4% | 100.0% | 71.4% | 100.0% | 100.0% | `57c6896ef32e6e19...` |
| **Crocodilus** | 6 | 0.4% | 83.3% | 83.3% | 16.7% | 0.0% | `0178782131396a7f...` |

## 4. 3B Agent 端侧判定与防误报要点
单靠安装前静态或离线沙箱存在 42.2% 触发盲区，必须部署端侧常驻 SG + 3B Agent：在运行期捕获“通话/会议软件活跃 + 引导侧载/解锁受限设置/开启无障碍”的跨应用实时风险链。

## 5. 关联 `[事件]` / `[APT]` 与本地溯源
- [【事件】 广东深圳假冒抖音客服关闭直播会员诱装会议软件共享屏幕](./%5B%E4%BA%8B%E4%BB%B6%5D%20%E5%B9%BF%E4%B8%9C%E6%B7%B1%E5%9C%B3%E5%81%87%E5%86%92%E6%8A%96%E9%9F%B3%E5%AE%A2%E6%9C%8D%E5%85%B3%E9%97%AD%E7%9B%B4%E6%92%AD%E4%BC%9A%E5%91%98%E8%AF%B1%E8%A3%85%E4%BC%9A%E8%AE%AE%E8%BD%AF%E4%BB%B6%E5%85%B1%E4%BA%AB%E5%B1%8F%E5%B9%95.md)
- [【事件】 假冒央行银联注销校园贷与微粒贷降息诱导FaceTime屏享清空额度案](../%5B%E9%87%91%E8%9E%8D%E6%AC%BA%E8%AF%88%5D%20Financial%20Fraud/%5B%E4%BA%8B%E4%BB%B6%5D%20%E5%81%87%E5%86%92%E5%A4%AE%E8%A1%8C%E9%93%B6%E8%81%94%E6%B3%A8%E9%94%80%E6%A0%A1%E5%9B%AD%E8%B4%B7%E4%B8%8E%E5%BE%AE%E7%B2%92%E8%B4%B7%E9%99%8D%E6%81%AF%E8%AF%B1%E5%AF%BCFaceTime%E5%B1%8F%E4%BA%AB%E6%B8%85%E7%A9%BA%E9%A2%9D%E5%BA%A6%E6%A1%88.md)
- [【事件】 假冒银联客服免费换低费率POS机刷卡激活扣押金399元诈骗7000人270万专案](../%5B%E9%87%91%E8%9E%8D%E6%AC%BA%E8%AF%88%5D%20Financial%20Fraud/%5B%E4%BA%8B%E4%BB%B6%5D%20%E5%81%87%E5%86%92%E9%93%B6%E8%81%94%E5%AE%A2%E6%9C%8D%E5%85%8D%E8%B4%B9%E6%8D%A2%E4%BD%8E%E8%B4%B9%E7%8E%87POS%E6%9C%BA%E5%88%B7%E5%8D%A1%E6%BF%80%E6%B4%BB%E6%89%A3%E6%8A%BC%E9%87%91399%E5%85%83%E8%AF%88%E9%AA%977000%E4%BA%BA270%E4%B8%87%E4%B8%93%E6%A1%88.md)
- [【事件】 辽宁本溪假银联信用卡提额诱装安全控件木马盗刷近八千](./%5B%E4%BA%8B%E4%BB%B6%5D%20%E8%BE%BD%E5%AE%81%E6%9C%AC%E6%BA%AA%E5%81%87%E9%93%B6%E8%81%94%E4%BF%A1%E7%94%A8%E5%8D%A1%E6%8F%90%E9%A2%9D%E8%AF%B1%E8%A3%85%E5%AE%89%E5%85%A8%E6%8E%A7%E4%BB%B6%E6%9C%A8%E9%A9%AC%E7%9B%97%E5%88%B7%E8%BF%91%E5%85%AB%E5%8D%83.md)
- [【事件】 银联会议与中银会议仿冒远控控屏诈骗](./%5B%E4%BA%8B%E4%BB%B6%5D%20%E9%93%B6%E8%81%94%E4%BC%9A%E8%AE%AE%E4%B8%8E%E4%B8%AD%E9%93%B6%E4%BC%9A%E8%AE%AE%E4%BB%BF%E5%86%92%E8%BF%9C%E6%8E%A7%E6%8E%A7%E5%B1%8F%E8%AF%88%E9%AA%97.md)
- [【事件】 GodFather 2025端侧虚拟化沙箱容器与Xposed运行时劫持银行木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20GodFather%202025%E7%AB%AF%E4%BE%A7%E8%99%9A%E6%8B%9F%E5%8C%96%E6%B2%99%E7%AE%B1%E5%AE%B9%E5%99%A8%E4%B8%8EXposed%E8%BF%90%E8%A1%8C%E6%97%B6%E5%8A%AB%E6%8C%81%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC.md)
- 本地一手数据源：`无障碍权限诱导攻击/调研结果/诱导手法汇总.md`、`无障碍权限诱导攻击/样本库/1769样本公开来源溯源表.csv`

## 6. 本地实采脱敏诱骗原话与伴随高危权限分布

### 6.1 伴随高危权限对比（本类 595 恶意样本 vs 70 良性对照）
| 伴随高危权限（`co_permissions`） | 本类恶意样本命中率 | 70 款良性对照命中率 | 差值信号 |
| :--- | ---: | ---: | :--- |
| `CALL_PHONE` | 584/595 (98.2%) | 10/70 (14.3%) | 恶意显著偏高 |
| `READ_CONTACTS` | 581/595 (97.6%) | 12/70 (17.1%) | 恶意显著偏高 |
| `RECEIVE_SMS` | 579/595 (97.3%) | 2/70 (2.9%) | 恶意显著偏高 |
| `SEND_SMS` | 579/595 (97.3%) | 6/70 (8.6%) | 恶意显著偏高 |
| `READ_SMS` | 579/595 (97.3%) | 2/70 (2.9%) | 恶意显著偏高 |
| `RECORD_AUDIO` | 54/595 (9.1%) | 4/70 (5.7%) | 双边常见（需结合上下文） |
| `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | 54/595 (9.1%) | 22/70 (31.4%) | 良性工具常见 |
| `PROCESS_OUTGOING_CALLS` | 43/595 (7.2%) | 1/70 (1.4%) | 双边常见（需结合上下文） |

### 6.2 本地实采脱敏诱骗原话摘录（源自 `1769样本公开来源溯源表.csv`）
| 家族 | 包名 | SHA-256 | 实采脱敏诱骗原话预览（`sample_lure_preview`） |
| :--- | :--- | :--- | :--- |
| **BankBot** | `com.leretes` | `3793cdf0ad01…` | [DEFAULT] Enter credit card information to verify your billing data |
| **BankBot** | `com.mygamejewelsclassic.app` | `6e2efaf4f189…` | The Services are provided by Google Inc. (“Google”), located at 1600 Amphitheatre Parkway, Mountain View, CA 94043, United States.… |
| **Monokle** | `com.skype.raider` | `024beb6513d8…` | [DEFAULT] %1$s requires an update to the Android Wear app. |
| **Monokle** | `com.sec.android.update.system` | `02bf4460d5e4…` | [DEFAULT] %1$s is having trouble with Google Play services. If the problem persists, please contact the developer for assistance. |
| **Monokle** | `com.system.security_update` | `0a2df7bf5619…` | [DEFAULT] Starts service on the boot |
| **Monokle** | `com.defianttech.diskdiggerpro` | `0cf2beac5e02…` | [DEFAULT] %1$s files found (%2$s ignored by <a href="https://#settings">settings</a>) |
| **Monokle** | `com.estrongs.android.pop` | `0d395d675eb6…` | [DEFAULT] %1$s won't work unless you enable Google Play services. |
| **Monokle** | `com.bbm` | `14aa69e66133…` | [DEFAULT] A newer version of BBM is required. |

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 Android_202611_SpyNote_WeChatMasquerade_99Perm_ClassGen12A11y_PackedDEX_2138f6e7](./samples/%5Bsample%5D%20Android_202611_SpyNote_WeChatMasquerade_99Perm_ClassGen12A11y_PackedDEX_2138f6e7.md)（家族：`SpyNote-WeChat-PackedAPK` · `SHA-256=2138f6e7b164...`）
- [【sample】 Android_202611_SpyNote_WeChatPkgMasquerade_99Perm_A11y_ZeroLauncher_fb66eb76](./samples/%5Bsample%5D%20Android_202611_SpyNote_WeChatPkgMasquerade_99Perm_A11y_ZeroLauncher_fb66eb76.md)（家族：`SpyNote-WeChatMasq` · `SHA-256=fb66eb769214...`）
- [【sample】 Android_SpyNote_2026BlockchainExtraComp_3dc24332](./samples/%5Bsample%5D%20Android_SpyNote_2026BlockchainExtraComp_3dc24332.md)（家族：`SpyNote` · `SHA-256=3dc24332f897...`）
- [【sample】 Android_SpyNote_2026Nov_WeChatPkgBlankLabel_800870d6](./samples/%5Bsample%5D%20Android_SpyNote_2026Nov_WeChatPkgBlankLabel_800870d6.md)（家族：`SpyNote` · `SHA-256=800870d67632...`）
- [【sample】 Android_SpyNote_2026TG88_MIUIScreenshot_34670aa2](./samples/%5Bsample%5D%20Android_SpyNote_2026TG88_MIUIScreenshot_34670aa2.md)（家族：`SpyNote` · `SHA-256=34670aa23c3e...`）
- [【sample】 Android_SpyNote_2026ZeroMetaEmbeddedAPK_f3fe3470](./samples/%5Bsample%5D%20Android_SpyNote_2026ZeroMetaEmbeddedAPK_f3fe3470.md)（家族：`SpyNote` · `SHA-256=f3fe34702fef...`）
- [【sample】 Android_SpyNote_BareJumpZeroUI_AndroidLabel_0f0f86e0](./samples/%5Bsample%5D%20Android_SpyNote_BareJumpZeroUI_AndroidLabel_0f0f86e0.md)（家族：`SpyNote` · `SHA-256=0f0f86e025dd...`）
- [【sample】 Android_SpyNote_DiscordPTB_TripleCrown_A11y_Admin_VPN_202611_1ca2a4da](./samples/%5Bsample%5D%20Android_SpyNote_DiscordPTB_TripleCrown_A11y_Admin_VPN_202611_1ca2a4da.md)（家族：`SpyNote` · `SHA-256=1ca2a4da6bc6...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
