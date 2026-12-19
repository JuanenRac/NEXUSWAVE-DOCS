<p align="center">
  <img src="images/NEXUSWAVE_BANNER.svg" alt="NEXUSWAVE-DOCS banner" width="100%">
</p>

# NEXUSWAVE-DOCS

<p align="center">
  <a href="README.md">English</a> |
  <a href="README_spa.md">Español</a> |
  <a href="README_deu.md">Deutsch</a> |
  <a href="README_fra.md">Français</a> |
  <a href="README_ita.md">Italiano</a> |
  <a href="README_jpn.md">日本語</a> |
  <b>简体中文</b> |
  <a href="README_por.md">Português</a>
</p>

### NEXUSWAVE 的文档、品牌与 README 生成器

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL--3.0--or--later-0284c7.svg" alt="License">
  <img src="https://img.shields.io/badge/Version-0.0.1-1d4ed8.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-94a3b8.svg" alt="Maturity">
</p>

---

**现状：** 0.0.1 版本只是骨架。目前只有最小结构及其测试；下述功能均为计划内容。尚未在真实硬件上做任何试验。

## 概述

NEXUSWAVE 是用于生成、处理、分发、监测和控制模拟调频广播的模块化平台，由节点、子系统和工具组成。它处理 MPX 基带信号，不产生也不放大射频。

本仓库保存生态系统的公开文档、品牌素材，以及为每个 NEXUSWAVE 仓库生成八种语言 README、横幅和图表的脚本，便于信息变化时重新生成。

标志中的 DT 字母组合属于 Digit@lion Technologies。

<p align="center">
  <img src="images/NEXUSWAVE_ECOSYSTEM.svg" alt="NEXUSWAVE" width="100%">
</p>

## 项目状态

🟢 已完成并验证 · 🟡 可用但有已知限制 · 🟠 部分完成或未验证 · 🔴 未完成

| 领域 | 状态 | 含义 |
|---|---|---|
| 软件 | 🟠 | 最小骨架；计划功能尚未编写。 |
| 测试 | 🟠 | 测试仅覆盖骨架。 |
| 硬件 | 🔴 | 尚未在真实硬件上运行。 |
| 文档 | 🟠 | 八种语言的 README 和初步说明，将随代码扩充。 |

## 计划范围

- 架构、接口、兼容性与安全文档
- 为所有仓库生成 README、横幅和图表
- 复制到每个仓库的通用校验与工具文件

## 架构

<p align="center">
  <img src="images/architecture.svg" alt="NEXUSWAVE-DOCS - 架构" width="100%">
</p>

主要组成部分: README generator, Brand builder, Figure builder, Shared checks.

## 仓库结构

<p align="center">
  <img src="images/repository-structure.svg" alt="NEXUSWAVE-DOCS - 仓库结构" width="100%">
</p>

## 快速开始

克隆仓库后运行检查和测试（需要 Python 3.11 或更高版本；其他工具取决于仓库所用语言）：

```bash
git clone https://github.com/JuanenRac/NEXUSWAVE-DOCS.git
cd NEXUSWAVE-DOCS
python tools/nexuswave_ci_validate.py
python tools/nexuswave_project_tool.py build-test .
```

## 基本规则

- 本仓库内容未在真实硬件上验证；结果来自文档、测试或模拟器。
- 关键保护由物理电路或独立控制器实现，任何角色或命令都不能取代；每个节点保持本地自治。
- 台架试验请使用假负载或不接射频级，并遵守所在国家的法律。

## 相关仓库

[NEXUSWAVE-CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) · [NEXUSWAVE-API](https://github.com/JuanenRac/NEXUSWAVE-API)

## 许可证

GPL-3.0-or-later。见 [LICENSE](LICENSE)。复用第三方代码前请检查其许可证。
