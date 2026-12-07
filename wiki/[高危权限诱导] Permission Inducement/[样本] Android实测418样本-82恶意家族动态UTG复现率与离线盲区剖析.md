---
title: "[样本] Android实测418样本-82恶意家族动态UTG复现率与离线盲区剖析"
schema_version: "2.3"
entry_type: "样本"
platform: "Android"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "本地实采 348 恶意 APK（82 家族）+ 70 良性 APK，全量静态审计 + 动态 UTG 跑测"
share_summary: "恶意动态复现无障碍 131/348 (37.6%)、未触达盲区 147/348 (42.2%)、老旧SDK超时 70/348 (20.1%)；良性 38/70 (54.3%) 复现且冷启动裸跳 0%"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Android"
  - "动态UTG"
  - "比例基线"
---

# [样本] Android实测418样本-82恶意家族动态UTG复现率与离线盲区剖析

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. 本地 418 款实采 APK 动态 UTG 跑测精确分桶
本页直接统计本地 `datasets/android/样本库/`（**348 款恶意 APK，覆盖 82 个家族** + **70 款开源良性 APK**）在 `01_实测应用分析/` 中的实测跑通与盲区比例，为“为何必须端侧常驻运行期检测 + 静态审计互补”提供直接实验证据：

### 恶意应用组（总计 348 款）
| 动态实测结果分桶（`01_实测应用分析/恶意应用`） | 应用数 | 占实测恶意样本比例 |
| :--- | ---: | ---: |
| `01_复现无障碍页面` | **131** | 37.6% |
| `02_跑通有UTG但未触发无障碍` | **147** | 42.2% |
| `03_未跑通_仅静态审计` | **70** | 20.1% |

### 良性对照组（总计 70 款）
| 动态实测结果分桶（`01_实测应用分析/良性对照`） | 应用数 | 占实测良性样本比例 |
| :--- | ---: | ---: |
| `01_复现无障碍授权页` | **38** | 54.3% |
| `02_跑通有UTG但未触发无障碍` | **26** | 37.1% |
| `03_未跑通_仅静态审计` | **6** | 8.6% |

## 2. 本地已下载 348 款恶意 APK 高频家族分布（Top 20）
| 本地已下载 APK 恶意家族（Top 20 / 共 82 个家族） | 实采 APK 数 | 占 348 恶意 APK 比例 |
| :--- | ---: | ---: |
| **SpyNote** | 14 | 4.0% |
| **Cerberus** | 13 | 3.7% |
| **Unattributed** | 13 | 3.7% |
| **BankBot** | 11 | 3.2% |
| **SpyMax** | 9 | 2.6% |
| **Coper** | 8 | 2.3% |
| **Ermac** | 8 | 2.3% |
| **GodFather** | 8 | 2.3% |
| **GoldDigger** | 8 | 2.3% |
| **Hook** | 8 | 2.3% |
| **Hydra** | 8 | 2.3% |
| **Octo** | 8 | 2.3% |
| **SharkBot** | 8 | 2.3% |
| **Sova** | 8 | 2.3% |
| **TeaBot** | 8 | 2.3% |
| **TrickMo** | 8 | 2.3% |
| **Anubis** | 7 | 2.0% |
| **Copybara** | 7 | 2.0% |
| **Crocodilus** | 6 | 1.7% |
| **EventBot** | 6 | 1.7% |

## 3. 闭环评审核心发现：三源互补消除 42.2% 离线动态盲区
1. **单次离线动态漏报机理量化**：恶意样本中有超过四成（`147/348 = 42.2%`）在离线沙箱中因登录墙、需点击深层业务菜单、C2 断网或强壳白屏而未弹出无障碍引导；另有约五分之一（`70/348 = 20.1%`）因老旧 `targetSdkVersion` 安装失败或超时。
2. **动态 UTG 的不可替代价值**：在成功复现无障碍的 131 款恶意样本中，动态 UTG 成功打穿 `TeaBot`/`Alien`/`FluBot` 强加密壳，并捕获纯静态无法看到的**系统页顶部通知横幅压栈（74/131 = 56.5%）**与**冷启动第一步裸跳（43/131 = 32.8% vs 良性 0/38 = 0.0%）**。
3. **端侧架构落地启示**：在真实用户设备上运行期常驻监听（SG）自然绕过了离线沙箱的“登录墙/断网/延迟激活”障碍，结合 3B Agent 实时语义判定即可在触发瞬间完成拦截。

## 4. 本地一手数据源
- `无障碍权限诱导攻击/datasets/android/样本库/`（348 恶意 APK + 70 良性 APK）
- `无障碍权限诱导攻击/调研结果/01_实测应用分析/` 与 `诱导手法汇总.md`

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 Android_Brata_4PermRecordLowOverlay_d9bc87ab](./samples/%5Bsample%5D%20Android_Brata_4PermRecordLowOverlay_d9bc87ab.md)（家族：`Brata` · `SHA-256=d9bc87ab45b0...`）
- [【sample】 Android_BRATA_TokenBNL_5Perm_ZeroA11y_FlagSecure_TapAPK_6327b82a](./samples/%5Bsample%5D%20Android_BRATA_TokenBNL_5Perm_ZeroA11y_FlagSecure_TapAPK_6327b82a.md)（家族：`BRATA` · `SHA-256=6327b82aaab7...`）
- [【sample】 Android_Cerberus_RawPkgLabelWhatsApp_e43ef02e](./samples/%5Bsample%5D%20Android_Cerberus_RawPkgLabelWhatsApp_e43ef02e.md)（家族：`Cerberus` · `SHA-256=e43ef02e91e3...`）
- [【sample】 BrasDex_GoogleDocsDualBtnTrap_b1441243](./samples/%5Bsample%5D%20BrasDex_GoogleDocsDualBtnTrap_b1441243.md)（家族：`BrasDex` · `SHA-256=b14412435de7...`）
- [【sample】 Coper_com.ublocked47tallcloud_16219c34](./samples/%5Bsample%5D%20Coper_com.ublocked47tallcloud_16219c34.md)（家族：`Coper` · `SHA-256=16219c346d9b...`）
- [【sample】 Coper_com.unfair.tuition_2d07ed26](./samples/%5Bsample%5D%20Coper_com.unfair.tuition_2d07ed26.md)（家族：`Coper` · `SHA-256=2d07ed267163...`）
- [【sample】 Coper_com.wreck.chef_33ece839](./samples/%5Bsample%5D%20Coper_com.wreck.chef_33ece839.md)（家族：`Coper` · `SHA-256=33ece8395604...`）
- [【sample】 Crocodilus_nuttiness.pamperer.cosmetics_6d55d90d](./samples/%5Bsample%5D%20Crocodilus_nuttiness.pamperer.cosmetics_6d55d90d.md)（家族：`Crocodilus` · `SHA-256=6d55d90d021b...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
