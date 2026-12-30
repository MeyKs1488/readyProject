'use client'

import styles from './page.module.css'
import { useState, useEffect } from 'react'
import axios from 'axios'
import { useRouter } from 'next/navigation'
import { useImmer } from 'use-immer';
import { getInitialUser, userDetailData, userChange } from '../lib/actions'
import Link from 'next/link'
// import saved_off from "@assets/saved_off.png"
// import saved_on from '@/assets/saved_on.png'
// import heart_off from "@/assets/heart_off.png"
// import heart_on from "@/assets/heart_on.png"

export default function Page() {
    const [isMounted, setIsMounted] = useState(false);
    const [dataUser, setDataUser] = useImmer({ id: "", name: "", email: "", created: "", avatar: "" })
    const [detailData, setDetailData] = useImmer(null)
    const [activeTab, setActiveTab] = useState("userPosts");

    const [changeActive, setChangeActive] = useState(false)
    const [nameChange, setNameChange] = useState("")
    const [avatarChange, setAvatarChange] = useState("")


    const router = useRouter()
    //onClick={() => router.push('/login')}//



    const handleDetailData = async (event) => {
        if (event && event.preventDefault) {
        event.preventDefault();
    }
        const response = await userDetailData(dataUser.id)
        if (response.status == 200) {
            setDetailData(response.data)
            console.log("Дані отримано")
            

        }
    }

    // const handleUserChange = async () => {
    // const formData = {
    //     "id": dataUser.id,
    //     "name": nameChange,
    //     "avatar": avatarChange.name,

    //     }
    // const response = await userChange(formData)
    // return response
    // }

    const handleUserChange = async () => {
    // 1. Створюємо СПРАВЖНІЙ контейнер для файлів
    const formData = new FormData();
    
    // 2. Додаємо ID
    formData.append("id", dataUser.id);
    
    // 3. Додаємо ім'я (якщо воно є)
    if (nameChange) {
        formData.append("name", nameChange);
    }
    
    // 4. Додаємо САМ ФАЙЛ, а не його ім'я! 
    // avatarChange - це об'єкт File, який ми отримали з e.target.files[0]
    if (avatarChange instanceof File) {
        formData.append("avatar", avatarChange);
    }

    try {
        // Відправляємо наш контейнер
        const response = await userChange(formData);
            // setDetailData(response.data)
            const saved = localStorage.getItem("user_session");
            const savedObject = JSON.parse(saved);
            savedObject.name = response.data.name;
            if (response.data.avatar) {
                savedObject.avatar = response.data.avatar; 
    }
            localStorage.setItem("user_session", JSON.stringify(savedObject));
            window.location.reload();
            return response
    } catch (error) {
        return error.response;
    }
}

    useEffect(() => {
        setIsMounted(true)
        const user = getInitialUser()
        setDataUser(user)
        setNameChange(user.name)
        setAvatarChange(user.avatar)
    }, [])

    useEffect(() => {
        if (isMounted && dataUser.id) {
            handleDetailData();
        }
    }, [isMounted, dataUser.id, dataUser.name, dataUser.avatar]);




    if (!isMounted) {return <div><p>...Завантаження сторінки</p></div>}


    return (
        <>
        <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&display=swap" rel="stylesheet"></link>

        {dataUser && detailData && isMounted ? (
            <>
                <div className={styles.screen}>
                    
                    <div className={styles.partProfile}>
                        <div className={styles.topPart}>
                            <div className={styles.contents}>
                                { !changeActive ? (
                                <img className={styles.avatarImg} src={dataUser.avatar} alt="Avatar" />) : (
                                <input 
                                                                type="file" 
                                                                onChange={(e) => {setAvatarChange(e.target.files[0])}}
                                                                className={styles.avatarImg} 
                                                                accept="image/*"
                                                            />)}
                                <div className={styles.basis}>
                                    { changeActive ? (<input className={styles.nameChange} type="text" value={nameChange} onChange={(e) => setNameChange(e.target.value)}/>) : (<p className={styles.name}>{dataUser.name}</p>) }
                                    <p className={styles.dateAndEmail}>{dataUser.email}</p>
                                </div>
                            </div>
                                {/* {detailData?.medals?.length > 0 ? (
                                    <div className={styles.medalBox}>
                                        {detailData.medals.map((medal) => (
                                            <div key={medal.id} className={styles.medalDiv}>
                                                <img 
                                                    className={styles.medal} 
                                                    alt={medal.name} 
                                                    src={medal.image} 
                                                    title={`${medal.description} (Отримано: ${new Date(medal.data_awarded).toLocaleDateString()})`}
                                                />          
                                            </div>
                                        ))}
                                    </div>
                                ) : (
                                    <div className={styles.notMedal}>
                                        {/* Пуста рамка */}
                                    {/* </div> */}
                            
                        </div>
                        <div className={styles.dounPart}>
                            <div className={styles.buttonPart}>
                                {/* <button className={styles.personalMessage}>Мої повідомлення</button> */}
                                <button className={styles.setingsProfile} onClick={() => {setChangeActive(!changeActive)}}>Редагувати профіль</button>
                                { changeActive ? (<button className={styles.buttonAccept} onClick={handleUserChange}>Підтвердити зміни</button>) : (<div></div>)}
                            </div>
                        </div>
                    </div>
                    
                    <div className={styles.partStatistic}>
                        <div className={styles.statistic}>
                            <p>Отримано лайків: {detailData.received_likes_count}</p>
                            <p>Залишено лайків: {detailData.left_likes_count}</p>
                            <p>Отримано коментарів: {detailData.received_coments_count}</p>
                            <p>Залишено коментарів: {detailData.left_coments_count}</p>
                        </div>
                    </div>

                    <div className={styles.partPosts}>
                        <div className={styles.buttonTabs}>
                            <button className={activeTab === "userPosts" ? styles.activeTab : ""} onClick={() => setActiveTab("userPosts")}>Мої пости</button>
                            <button className={activeTab === "saved" ? styles.activeTab : ""} onClick={() => setActiveTab("saved")}>Збережено</button>
                            <button className={activeTab === "like" ? styles.activeTab : ""} onClick={() => setActiveTab("like")}>Вподобані</button>
                        </div>
                        
                        <div className={styles.posts}>
                            {activeTab === "userPosts" && (
                                <div className={styles.myPosts}>
                                    <Link href={"post/create"}>
                                    <div className={styles.addPost}>
                                        <p>+</p>
                                    </div>
                                    </Link>
                                    {detailData.posts.length > 0 ? (
                                        detailData.posts.map((post) => (
                                            <div className={styles.post} key={post.id}>
                                                                <Link href={`post/${post.id}`}>
                                                                    <div className={styles.myNameStatus}>
                                                                        <p className={styles.myStatus}>{post.status_post}</p>
                                                                    </div>
                                            
                                                                    <div className={styles.contents}>
                                                                        <p className={styles.title}>{post.title}</p>
                                                                        <div className={styles.categoryDiv}>
                                                                            { post.category ? <p className={styles.category}>{post.category}</p> : <p className={styles.category}>Не визначенно</p>}
                                                                            { post.sub_category ? <p className={styles.subCategory}>{post.sub_category}</p> : <p className={styles.subCategory}>Не визначенно</p>}
                                                                        </div>
                                                                    </div>
                                                                    <div className={styles.rating}>
                                                                        <div className={styles.calculatedDiv}>
                                                                            <div className={styles.calculated}>
                                                                                <img 
                                                                                src={post.liked_by?.includes(dataUser.id) ? "/heart_on.WebP" : "/heart_off.WebP"} 
                                                                                width="30" 
                                                                                className={styles.likeIcon}
                                                                            />
                                                                                <span className={styles.calculatedSpan}>{post.likes_count ? post.likes_count : "0"}</span>  
                                                                            </div>
                                                                            <div className={styles.calculated}>
                                                                                <img 
                                                                                src="/comment.WebP"
                                                                                width="30" 
                                                                                className={styles.commentIcon}/>
                                                                                <span className={styles.calculatedSpan}>{post.comments_count ? post.comments_count : "0"}</span>
                                                                            </div>
                                                                        </div>
                                                                        <div className={styles.notCalculated}>
                                                                            <img 
                                                                            src={post.saved_by?.includes(dataUser.id) ? "/saved_on.WebP" : "/saved_off.WebP"} 
                                                                            width="30" 
                                                                            className={styles.saveIcon}
                                                                        />
                                                                        </div>
                                                                    </div>
                                                                </Link>
                                                            </div>
                                        ))
                                    ) : (
                                        <div className={styles.notPosts}>
                                            <p className={styles.textNotPosts}>У вас немає постів</p>
                                        </div>
                                    )}
                                </div>
                            )}

                            {activeTab === "saved" && (
                                <div>
                                    {detailData.saved_posts.length > 0 ? (
                                        detailData.saved_posts.map((post) => (
                                            <div className={styles.post} key={post.id}>
                    <Link href={`post/${post.id}`}>
                        <div className={styles.nameStatus}>
                            <div className={styles.nameAvatar}>
                                <img className={styles.userAvatar} src={post.user_avatar} alt="avatar"/>
                                <p className={styles.name}>{post.user_name}</p>
                            </div>
                            <p className={styles.status}>{post.status_post}</p>
                        </div>

                        <div className={styles.contents}>
                            <p className={styles.title}>{post.title}</p>
                            <div className={styles.categoryDiv}>
                                { post.category ? <p className={styles.category}>{post.category}</p> : <p className={styles.category}>Не визначенно</p>}
                                { post.sub_category ? <p className={styles.subCategory}>{post.sub_category}</p> : <p className={styles.subCategory}>Не визначенно</p>}
                            </div>
                        </div>
                        <div className={styles.rating}>
                            <div className={styles.calculatedDiv}>
                                <div className={styles.calculated}>
                                    <img 
                                    src={post.liked_by?.includes(dataUser.id) ? "/heart_on.WebP" : "/heart_off.WebP"} 
                                    width="30" 
                                    className={styles.likeIcon}
                                />
                                    <span className={styles.calculatedSpan}>{post.likes_count ? post.likes_count : "0"}</span>  
                                </div>
                                <div className={styles.calculated}>
                                    <img 
                                    src="/comment.WebP"
                                    width="30" 
                                    className={styles.commentIcon}/>
                                    <span className={styles.calculatedSpan}>{post.comments_count ? post.comments_count : "0"}</span>
                                </div>
                            </div>
                            <div className={styles.notCalculated}>
                                <img 
                                src={post.saved_by?.includes(dataUser.id) ? "/saved_on.WebP" : "/saved_off.WebP"} 
                                width="30" 
                                className={styles.saveIcon}
                            />
                            </div>
                        </div>
                    </Link>
                </div>
                                        ))
                                    ) : (
                                        <div className={styles.notSavedPosts}>
                                            <p className={styles.textNotPosts}>У вас немає збережених постів</p>
                                        </div>
                                    )}
                                </div>
                            )}

                            {activeTab === "like" && (
                                <div>
                                    {detailData.liked_posts.length > 0 ? (
                                        detailData.liked_posts.map((post) => (
                                           <div className={styles.post} key={post.id}>
                    <Link href={`post/${post.id}`}>
                        <div className={styles.nameStatus}>
                            <div className={styles.nameAvatar}>
                                <img className={styles.userAvatar} src={post.user_avatar} alt="avatar"/>
                                <p className={styles.name}>{post.user_name}</p>
                            </div>
                            <p className={styles.status}>{post.status_post}</p>
                        </div>

                        <div className={styles.contents}>
                            <p className={styles.title}>{post.title}</p>
                            <div className={styles.categoryDiv}>
                                { post.category ? <p className={styles.category}>{post.category}</p> : <p className={styles.category}>Не визначенно</p>}
                                { post.sub_category ? <p className={styles.subCategory}>{post.sub_category}</p> : <p className={styles.subCategory}>Не визначенно</p>}
                            </div>
                        </div>
                        <div className={styles.rating}>
                            <div className={styles.calculatedDiv}>
                                <div className={styles.calculated}>
                                    <img 
                                    src={post.liked_by?.includes(dataUser.id) ? "/heart_on.WebP" : "/heart_off.WebP"} 
                                    width="30" 
                                    className={styles.likeIcon}
                                />
                                    <span className={styles.calculatedSpan}>{post.likes_count ? post.likes_count : "0"}</span>  
                                </div>
                                <div className={styles.calculated}>
                                    <img 
                                    src="/comment.WebP"
                                    width="30" 
                                    className={styles.commentIcon}/>
                                    <span className={styles.calculatedSpan}>{post.comments_count ? post.comments_count : "0"}</span>
                                </div>
                            </div>
                            <div className={styles.notCalculated}>
                                <img 
                                src={post.saved_by?.includes(dataUser.id) ? "/saved_on.WebP" : "/saved_off.WebP"} 
                                width="30" 
                                className={styles.saveIcon}
                            />
                            </div>
                        </div>
                    </Link>
                </div>
                                        ))
                                    ) : (
                                        <div className={styles.notLikedPosts}>
                                            <p className={styles.textNotPosts}>У вас немає лайкнутих постів</p>
                                        </div>
                                    )}
                                </div>
                            )}
                        </div>
                    </div>
                </div>
            </>
        ) : (
            <div className={styles.screenNotProfile}>
                <p className={styles.explanatoryTextNotProfile}>Щоб користуватися всіма функціями та мати доступ до особистого профілю, увійдіть або зареєструйтесь у <span className={styles.startHubNotProfile}>StartHub</span></p>
                <div className={styles.ButtonDivNotProfile}>
                    <div className={styles.positionButtonNotProfile}>
                        <p className={styles.textButtonNotProfile}>Вже є аккаунт?</p>
                        <button className={styles.buttonNotProfile} onClick={() => router.push("/profile/login")}>Увійти</button>
                    </div>
                    <div className={styles.positionButtonNotProfile}>
                        <p className={styles.textButtonNotProfile}>Вперше тут?</p>
                        <button className={styles.buttonNotProfile} onClick={() => router.push("/profile/register")}>Зареєструватись</button>
                    </div>
                </div>
            </div>
        )}
    </>
        )
    }