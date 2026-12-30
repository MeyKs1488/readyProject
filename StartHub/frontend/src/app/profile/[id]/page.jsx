// чужий профіль

'use client'

import styles from './page.module.css'
import { useState, useEffect } from 'react'
import axios from 'axios'
import { getInitialUser, anotherUser, userDetailData } from '@/app/lib/actions'
import Link from 'next/link'
import { useRouter } from 'next/navigation';
import { useImmer } from 'use-immer'
import { useParams } from 'next/navigation'

export default function Page() {
    const [isMounted, setIsMounted] = useState(false)
    const [dataUser, setDataUser] = useImmer({ id: "", name: "", email: "", created: "" }) //відвідувач
    const [profileUser, setProfileUser] = useImmer(null)
    const [detailData, setDetailData] = useImmer(null)
    const params = useParams()

    const handleUserInfo = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
    const user_id = params.id
    const another_user = anotherUser(user_id)
    setProfileUser(another_user)
    }

    const handleDetailData = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
    const user_id = params.id
    const another_user = userDetailData(user_id)
    setDetailData(another_user)
    }

    useEffect(() => {
        handleUserInfo()
    }, [])


    useEffect(() => {
        handleDetailData()
    }, [])


    useEffect(() => {
        setIsMounted(true)
        const user = getInitialUser()
        setDataUser(user)
    }, [])

    if (!isMounted) {return <div><p>...Завантаження сторінки</p></div>}

    return (
    <>
    {profileUser && detailData ? (
        <div className="screen">
                <div className="partProfile">
                    <div className="topPart">
                        <div className="contents">
                            <img/>
                            <div className="basis">
                                <p className="name">{profileUser.name}</p>
                                <p className="dateAndEmail">{profileUser.email}</p>
                            </div>
                        </div>
                        <div className="medals">
                            { detailData?.medals?.length > 0 ? <div>
                                {detailData.medals.map((medal) => (
                                    <div key={medal.id}>
                                        <img className="medal" alt={medal.name} src={medal.image} title={`${medal.description} (Отримано: ${new Date(medal.data_awarded).toLocaleDateString()})`}/>          
                                    </div>
                                ))}
                                </div> : <div className="notMedal">
                                    {/* <img/> Це буде пуста рамка */}
                                </div>
                                }
                        </div>
                    </div>
                    <div className="dounPart">
                        <div className="buttonPart">
                            <button className="personalMessage">Написати</button>
                        </div>
                    </div>
                </div>
                <div className="partStatistic">
                    <div className="statistic">
                        <p>Отримано лайків: {detailData.received_likes_count}</p>
                        <p>Залишено лайків: {detailData.left_likes_count}</p>
                        <p>Отримано коментарів: {detailData.received_coments_count}</p>
                        <p>Залишено коментарів: {detailData.left_coments_count}</p>
                    </div>

                    { activeTab === "userPosts" && <div>
                            {detailData.posts.length > 0 ? (
                            detailData.posts.map((post) => (
                                <div className="post" key={post.id}>
                                    <Link href={`/post/${post.id}`}>
                                    <div className="nameDate">
                                        <p className="name">{post.name}</p>
                                        <p className="date">{post.created}</p>
                                    </div>
                                    <div className="contents">
                                        <div className="categoryDiv">
                                        <p className="category">{post.category}</p>
                                        <p className="subCategory">{post.subCategory}</p>
                                        </div>
                        
                                        <p className="title">{post.title}</p>
                                        
                                    </div>
                                    <div className="statusDiv">
                                        <p className="status">{post.status}</p>
                                    </div>
                                    </Link>
                                    <div className="rating">
                                        <div>
                                            <button className="calculatedButton">
                                                {/* // <img className="calculatedImg" src={post.liked_by.includes(id) ? heart_on : heart_off}/> */}
                                                <span className="calculatedSpan">{post.likes_count}</span>
                                            </button>
                                            <button className="calculatedButton">
                                                <img className="calculatedImg"/>
                                                <span className="calculatedSpan">{post.coments_count}</span>
                                            </button>
                                        </div>
                                        <div>
                                            <button className="notCalculatedButton">
                                                {/* // <img className="notCalculatedImg" src={post.saved_by.includes(id) ? saved_on : saved_off}/> */}
                                            </button>
                                        </div>
                                    </div>
                                </div>
                            ))
                            ) : (
                                <div className="notPosts">
                                    <p className="textNotPosts">У користувача немає постів</p>
                                </div>
                            )} 
                        </div> }                                        

                    </div>
                </div>) : (<div><p>Сталася помилка</p></div>)}
    </>)
}