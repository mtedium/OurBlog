from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Table, Column, Integer, ForeignKey, DateTime, Text
from . import db

# 文章 - 标签(n - n)中间表
article_tag = Table(
    "article_tag", db.metadata,
    Column("article_id", Integer, ForeignKey("article.id"), primary_key=True),
    Column("tag_id", Integer, ForeignKey("tag.id"), primary_key=True)
)


# 用户表
class User(db.Model):
    __tablename__ = "user"
    # id
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    # 用户名
    username: Mapped[str] = mapped_column(db.String(30), unique=True, nullable=False)
    # 密码
    password: Mapped[str] = mapped_column(db.String(128), nullable=False)
    # 邮箱
    email: Mapped[Optional[str]] = mapped_column(db.String(50))
    # 管理员
    is_admin: Mapped[bool] = mapped_column(default=False)
    # 创建时间
    create_time: Mapped[datetime] = mapped_column(default=datetime.now)

    # 一个用户能发多篇文章，多条评论
    articles: Mapped[List["Article"]] = relationship(back_populates="author")
    comments: Mapped[List["Comment"]] = relationship(back_populates="user")

# 文章分类表
class Category(db.Model):
    __tablename__ = "category"
    # id
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    # 分类名字
    name: Mapped[str] = mapped_column(db.String(30), unique=True, nullable=False)
    # 一个分类下有很多篇文章
    articles: Mapped[List["Article"]] = relationship(back_populates="category")
# 文章标签表
class Tag(db.Model):
    __tablename__ = "tag"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(db.String(20), unique=True, nullable=False)
    # 文章和标签的多对多关系
    articles: Mapped[List["Article"]] = relationship(secondary=article_tag, back_populates="tags")
# 博客文章表
class Article(db.Model):
    __tablename__ = "article"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(db.String(100), nullable=False)
    # 正文
    content: Mapped[str] = mapped_column(Text, nullable=False)
    create_time: Mapped[datetime] = mapped_column(default=datetime.now)
    update_time: Mapped[datetime] = mapped_column(default=datetime.now, onupdate=datetime.now)
    # 外键绑定
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("user.id"))
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey("category.id"))
    # 钩子
    author: Mapped["User"] = relationship(back_populates="articles")
    category: Mapped["Category"] = relationship(back_populates="articles")
    tags: Mapped[List["Tag"]] = relationship(secondary=article_tag, back_populates="tags")
    comments: Mapped[List["Comment"]] = relationship(back_populates="article")
# 评论表
class Comment(db.Model):
    __tablename__ = "comment"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    content: Mapped[str] = mapped_column(db.String(500), nullable=False)
    create_time: Mapped[datetime] = mapped_column(default=datetime.now)

    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("user.id"))
    article_id: Mapped[int] = mapped_column(Integer, ForeignKey("article.id"))

    user: Mapped["User"] = relationship(back_populates="comments")
    article: Mapped["Article"] = relationship(back_populates="comments")

# 留言表
class Message(db.Model):
    __tablename__ = "message"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    # 留言昵称
    nickname: Mapped[str] = mapped_column(db.String(30), nullable=False)
    # 留言内容
    content: Mapped[str] = mapped_column(db.String(500), nullable=False)
    # 联系邮箱（选填）
    email: Mapped[Optional[str]] = mapped_column(db.String(50))
    # 留言时间
    create_time: Mapped[datetime] = mapped_column(default=datetime.now)

# 网站全局配置表
class SiteConfig(db.Model):
    __tablename__ = "site_config"
    id: Mapped[int] = mapped_column(primary_key=True)
    # 网站名称
    site_name: Mapped[str] = mapped_column(db.String(50), nullable=False)
    # 网站简介
    site_desc: Mapped[Optional[str]] = mapped_column(Text)
    # 底部信息
    footer_text: Mapped[Optional[str]] = mapped_column(db.String(255))
    # 建站时间
    build_time: Mapped[datetime] = mapped_column(default=datetime.now)