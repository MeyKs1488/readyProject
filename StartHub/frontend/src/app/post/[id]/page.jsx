'use client'

import styles from './page.module.css'
import { useState, useEffect, useRef } from 'react'
import axios from 'axios'
import { getInitialUser, postInfo, postLikeAction, postSaveAction, postCommentCreated } from '@/app/lib/actions'
import Link from 'next/link'
import { useRouter } from 'next/navigation';
import { useImmer } from 'use-immer'
import { useParams } from 'next/navigation'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'




export default function Page() {
    const [isMounted, setIsMounted] = useState(false)
    const [like, setLike] = useState(null)
    const [save, setSave] = useState(null)
    const [dataUser, setDataUser] = useImmer({ id: "", name: "", email: "", created: "" })
    const [dataPost, setDataPost] = useImmer(null)
    const [commentButton, setCommentButton] = useState(false)
    const [commentText, setCommentText] = useState("")
    const [commentMessage, setCommentMessage] = useState(null)
    const [commentMessageError, setCommentMessageError] = useState(null)
    const params = useParams()
    const router = useRouter();

    const textareaRef = useRef(null);

    const handlePostInfo = async (event) => {
    if (event && event.preventDefault) {
        event.preventDefault();
    }
    const post_id = params.id
    const response = await postInfo(post_id)
    if (response.status == 200) {
        setDataPost(response.data)
    } else if (response.status == 400) {
        return <p>Сторінка не знайдена</p>
    } else if (response.status == 404) {
    }
}

    const handleLike = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
    if (!dataUser.id) {
        router.push("/profile")
    } else {
        const data = {
        user_id: dataUser.id,
        post_id: dataPost.id
        }
        postLikeAction(data)
        return setLike(!like)
    }
    }
    

    const handleSave = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
    if (!dataUser.id) {
        router.push("/profile")
    } else {
    const data = {
        user_id: dataUser.id,
        post_id: dataPost.id
    }
    postSaveAction(data)
    return setSave(!save)
    }
}

    const handleComment = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
    if (!dataUser.id) {
        router.push("/profile")
    } else {
    const data_comment = {
        user_id: dataUser.id,
        post_id: dataPost.id,
        text: commentText,
    }
    const response = await postCommentCreated(data_comment)
    if (response.status == 200) {
        return (handleCommentMessage200())
    } else {return handleCommentMessageNot200()}
    }}

    const handleCommentMessage200 = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
    setCommentMessageError("")
    setCommentText("")
    setCommentMessage("Коментар опубліковано")
    setTimeout(() => {
        setCommentMessage(null)
    }, 3500)
    }

    const handleCommentMessageNot200 = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
    setCommentMessage("")
    setCommentText("")
    setCommentMessageError("Виникла проблема з публікацією")
    setTimeout(() => {
        setCommentMessageError(null)
    }, 3500)
    }


    useEffect(() => {
        setIsMounted(true)
        const user = getInitialUser()
        setDataUser(user)
    }, [])

    useEffect(() => {
        handlePostInfo()
    }, [])

    useEffect(() => {
        if (!dataPost || !dataUser) {
            setLike(false)
            setSave(false)
            return;
        }
        setLike(dataPost.liked_by.includes(dataUser.id))
        setSave(dataPost.saved_by.includes(dataUser.id))
    }, [dataPost, dataUser, isMounted])

    if (!isMounted) {return <div className={styles.loading}><p className={styles.loadingP}>...Завантаження сторінки</p></div>}

    const handleInput = (e) => {
    const element = textareaRef.current;
    if (element) {
      // Скидаємо висоту, щоб scrollHeight розрахувався правильно
      element.style.height = 'auto';
      // Встановлюємо нову висоту на основі контенту
      element.style.height = `${element.scrollHeight}px`;
    }
  };

    return (
        <>
        <link href="https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&display=swap" rel="stylesheet"></link>
        <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&display=swap" rel="stylesheet"></link>
            {dataUser && dataPost ? (
                <div className={styles.screen}>
                    <div className={styles.information}>
                        <div className={styles.nameDate}>
                            <div className={styles.avatarName}>
                                <img src={dataPost.user_avatar} className={styles.avatar}/>
                                <p className={styles.name}>{dataPost.user_name}</p>
                            </div>
                            <p className={styles.date}>{dataPost.created}</p>
                        </div>
                        <div className={styles.configure}>
                        {/* <div className={styles.status}> */}
                            { dataPost.status_post ? <p className={styles.statusPost}>Категорія: {dataPost.status_post}</p> : <p className={styles.statusPost}>Статус: Не визначенно</p>}
                        {/* </div> */}
                        {/* <div className={styles.categorySubCategory}> */}
                            { dataPost.category ? <p className={styles.category}>Категорія: {dataPost.category}</p> : <p className={styles.category}>Категорія: Не визначенно</p>}
                            { dataPost.sub_category ? <p className={styles.subCategory}>ПідКатегорія: {dataPost.sub_category}</p> : <p className={styles.subCategory}>ПідКатегорія: Не визначенно</p>}
                        {/* </div> */}
                        </div>
                        <div className={styles.main}>
                            <p className={styles.title}>{dataPost.title}</p>
                            <div className={styles.content}>
                                <ReactMarkdown remarkPlugins={[remarkGfm]}>{dataPost.content}</ReactMarkdown>
                            </div>
                            {/* <p className={styles.content}>{dataPost.content}</p> */}
                        </div>
                    </div>
                    {!dataUser ? (<p className={styles.notAccountStatistic}>Без акаунту ви не зможете залишити реакцію на пост</p>) : (<></>)}

                    <div className={styles.statistics}>
                        <div className={styles.measured}>
                            <div className={styles.measuredButton} onClick={handleLike}>
                                <img 
                                    src={like ? "/heart_on.WebP" : "/heart_off.WebP"} 
                                    width="30" 
                                    className={styles.likeIcon}
                                />
                                <p className={styles.countText}>{dataPost.likes_count}</p>
                            </div>
                            <div className={styles.measuredButton} onClick={() => setCommentButton(!commentButton)}>
                                <img 
                                    src="/comment.WebP" 
                                    width="30" 
                                    className={styles.commentIcon}
                                />
                                <p className={styles.countText}>{dataPost.comments_count}</p>
                            </div>
                        </div>
                        <div className={styles.notMeasured} onClick={handleSave}>
                            <img 
                                src={save ? "/saved_on.WebP" : "/saved_off.WebP"} 
                                width="30" 
                                className={styles.saveIcon}
                            />
                        </div>
                    </div>

                    {commentMessageError ? <p className={styles.commentMessageError}>{commentMessageError}</p> : <p className={styles.commentMessageError}></p>}
                    {commentMessage ? <p className={styles.commentMessage}>{commentMessage}</p> : <p className={styles.commentMessage}></p>}

                    <form onSubmit={handleComment} className={styles.commentCreate}>
                        <textarea 
                            value={commentText}
                            onChange={(e) => setCommentText(e.target.value)}
                            className={styles.inputComment}
                            placeholder="Напишіть коментар..."
                            ref={textareaRef}
                            onInput={handleInput}
                            rows={1}
                        />
                        <button type="submit"
                        className={styles.button}>Опублікувати</button>
                    </form>

                    {commentButton ? (
                        <div className={styles.commentsSection}>
                            {dataPost.comments.length > 0 ? (
                                dataPost.comments.map((comment) => (
                                    <div key={comment.id} className={styles.commentItem}>
                                        <div className={styles.commentNameDate}>
                                            <div className={styles.avatarName}>
                                                <img 
                                                src={comment.user_avatar}
                                                className={styles.commentAvatar}
                                                />
                                                <p className={styles.commentUser}>{comment.user_name}</p>
                                            </div>
                                            <p className={styles.commentDate}>{comment.created}</p>
                                        </div>
                                        <p className={styles.commentText}>{comment.text}</p>
                                    </div>
                                ))
                            ) : (
                                <p className={styles.noComments}>Коментарів немає</p>
                            )}
                        </div>
                    ) : (
                        <div 
                            className={styles.toggleComments} 
                            onClick={() => setCommentButton(!commentButton)}
                        >
                            Відкрити коментарі
                        </div>
                    )}
                </div>
            ) : (
                <div className={styles.loadingContainer}></div>
            )}
        </>
    )
}