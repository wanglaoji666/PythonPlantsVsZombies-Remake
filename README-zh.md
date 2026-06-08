# PythonPlantsVsZombies
基于 Python + Pygame 实现的《植物大战僵尸》简易版，用于个人学习与非商业用途。  
原项目：marblexu/PythonPlantsVsZombies  
本仓库为**课堂二次开发版本**，在原版基础上增加/修复了多项功能。

## 原项目功能
### 已实现植物
- 向日葵（Sunflower）
- 豌豆射手（Peashooter）
- 坚果（Wall-nut）
- 寒冰射手（Snow Peashooter）
- 樱桃炸弹（Cherry Bomb）
- 三重射手（Threepeashooter）
- 大嘴花（Chomper）
- 小喷菇（Puffshroom）
- 土豆地雷（Potato Mine）
- 地刺（Spikeweed）
- 胆小菇（Scaredyshroom）
- 窝瓜（Squash）
- 火爆辣椒（Jalapeno）
- 阳光菇（Sunshroom）
- 寒冰菇（Ice Shroom）
- 魅惑菇（Hypno Shroom）

### 已实现僵尸
- 普通僵尸（Zombie）
- 旗帜僵尸（Flag Zombie）
- 路障僵尸（Conehead Zombie）
- 铁桶僵尸（Buckethead Zombie）
- 读报僵尸（Newspaper Zombie）

### 游戏特性
- 使用 JSON 存储关卡数据（僵尸位置/时间、背景等）
- 开局可选择植物卡片
- 支持：白昼关卡、夜晚关卡、卡片滚动选卡、坚果保龄球

## ✅ 本版本新增/修改内容（课堂开发）
- 修复选关逻辑，**新增第 6 关**，完善选关系统
- 修复土豆地雷无法正常爆炸的 Bug


## 运行环境
- Python 3.7（推荐，其他 3.x 也可运行）
- Pygame 1.9

## 运行方式
```bash
python main.py

# Demo
![demo1](https://raw.githubusercontent.com/marblexu/PythonPlantsVsZombies/master/demo/demo1.jpg)
![demo2](https://raw.githubusercontent.com/marblexu/PythonPlantsVsZombies/master/demo/demo2.jpg)
