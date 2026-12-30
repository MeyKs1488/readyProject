import { useState, useEffect } from "react";
import { useImmer } from "use-immer";
import axios from "axios";
import trophyIcon from './assets/icon_trophy.png';
import iconCold from "./assets/icon_gold_coin.png";
import errorIcon from "./assets/belle_boss_gg_pin.png";
import powerPoint from "./assets/icon_power_point.webp";
import shelly from "./assets/shelly_pin.png";
import championship from "./assets/spray_bsc.png"
import gears from "./assets/gear_base_empty.png";
import winStreak from "./assets/spray_fire_love.png";
import level from "./assets/icon_knockout_5v5_power_level.png"



export function BrawlStats() {
    const [loading, setLoading] = useState(false);
    const [data, setData] = useImmer(null);
    const [tag, setTag] = useState("");
    const [error, setError] = useState(null);
    // const [req, setReq] = useState(false)

    
    
    
   
        
        

    


    const handlSubmin = async (event) => {
        event.preventDefault();

        if (!tag) return;

        const cleanTag = tag.trim().replace("#", "");

        try {
            setLoading(true)
            setError(null)
            const response = await axios.get(`http://127.0.0.1:8000/statistic/${tag}/`)
            // const response = await axios.get(`/api/statistic/${tag}/`)
            setData(response.data)
            
            } catch (error) {
                console.log("Помилка сторінки. Код помилки: " + error)
                setError(true)
                setData(null)
            } finally {
                setLoading(false)
            }
    } 



    return (
        <>
        <div className="app-wrapper">
            <div className="content">
        <div>
        <form onSubmit={handlSubmin}> 
            <p className="mainDescription">Find all account information by specified ID</p>
            <div className="p-input">
                <p>#</p>
            <input 
            className="input"
            type="text"
            value={tag}
            onChange={(e) => setTag(e.target.value)}
            />
            </div>
            <button type="submit" className="button">{loading ? "...search" : "Find a player"}</button>
        </form>
        </div>

        {data && !error && (
            <div key={data.player_info.tag} className="statsCountainer">
                <div className="profile">
                <div className="playerProfile">
                    <img
                    className="playerImg"
                    src={data.player_info.icon}
                    alt="Player icon"
                    />
                    <div className="ppp">
                        <p className="playerName">{data.player_info.name}</p>
                        <p className="playerTag">{data.player_info.tag}</p>
                        <p className="trophies">{data.trophies.current} / {data.trophies.highest}</p>
                    </div>
                </div>
            <div className="playerClub">
                <img
                className="clubImg"
                src={data.club.icon}
                alt="Club icon"
                />
                <div className="ppp">
                <p className="clubName">{data.club.name}</p>
                <p className="clubTag">{data.club.tag}</p>
                <div className="stat-item">
                <p className="clubTrophies">{data.club.trophies}</p>
                </div>
                </div>
                </div>
            </div>

                <div className="detailInformation">
                    <div className="stat-item">
                        <img src="" className="mini-icon"/>
                    <p className="trio">Trio victories: {data.victories.trio}</p>
                    </div>
                    <div className="stat-item">
                        <img src="https://cdn.brawlify.com/game-modes/regular/48000006.png" className="mini-icon"/>
                    <p className="solo">Solo victories: {data.victories.solo}</p>
                    </div>
                    <div className="stat-item">
                        <img src="https://cdn.brawlify.com/game-modes/regular/48000009.png" className="mini-icon"/>
                    <p className="duo">Duo victories: {data.victories.duo}</p>
                    </div>
                    <div className="stat-item">
                    <img src={championship} className="mini-icon"/>
                    <p>The last championship: {data.champion}</p>
                    </div>
                </div>
                <div className="brawlersStats">
                    <div className="stat-item">
                        <img src={shelly} className="mini-icon"/>
                    <p className="brawlers">Brawlers: {data.brawlers} / 100</p>
                    </div>
                    <div className="stat-item">
                        <img src="https://brawlify.com/images/icons/star-power.png" className="mini-icon"/>
                    <p className="star">HiperCharges: {data.hyperCharges} / {data.brawlers}</p>
                    </div>
                    <div className="stat-item">
                        <img src="https://brawlify.com/images/icons/star-power.png" className="mini-icon"/>
                    <p className="star">Starpowers: {data.starPowers} / {data.brawlers * 2}</p>
                    </div>
                    <div className="stat-item">
                        <img src="https://brawlify.com/images/icons/gadget.png" className="mini-icon"/>
                    <p className="gadgets">Gadgets: {data.gadgets} / {data.brawlers * 2}</p>
                    </div>
                    <div className="stat-item">
                        <img src={gears} className="mini-icon"/>
                    <p className="gears">Gears: {data.gears} / {data.brawlers * 6}</p>
                    </div>
                    </div>
                
                <div className="full">
                    <p className="fullP">Not enough for a full purchase:</p>
                    <div className="stat-item">
                        <img src={iconCold} className="mini-icon"/>
                    <p className="fullLevel">Full level: {data.full_pumping_level_gold} gold /</p>
                    </div>
                    <div className="stat-item">
                        <img src={powerPoint} className="mini-icon"/>
                    <p className="fullLevel"> {data.full_pumping_level_power_points} power points</p>
                    </div>
                    <div className="stat-item">
                        <img src="https://brawlify.com/images/icons/star-power.png" className="mini-icon"/>
                        <p className="fullStar">Full starPowers: {data.full_starPowers_prise}</p>
                        <img src={iconCold} className="mini-icon"/>
                    </div>
                    <div className="stat-item">
                        <img src="https://brawlify.com/images/icons/gadget.png" className="mini-icon"/>
                        <p className="fullGadgets">Full gadgets: {data.full_gadgets_prise}</p>
                        <img src={iconCold} className="mini-icon"/>
                    </div>
                    <div className="stat-item">
                        <img src={gears} className="mini-icon"/>
                        <p className="fullGears">Full gears: {data.full_gears_prise}</p>
                        <img src={iconCold} className="mini-icon"/>
                    </div>
                </div>
                <div className="staffing">
                <p className="staffingCurrent">Staffing of existing brawlers: {data.staffing.staffing_current}</p>
                <p className="StaffingGlobal">Staffing all brawlers: {data.staffing.staffing_global}</p>
                <div className="stat-item">
                        <img src="" className="mini-icon"/>
                    <p className="time">Total time: {data.time} hours</p>
                    </div>
                <div className="stat-item">
                    <img className="mini-icon" src={winStreak}/>
                    <p>Max win streak: {data.max_win_streak}</p>
                </div>
                </div>
                <div className="level">
                    <div className="stat-item">
                        <p>Level 11: {data.level_11}</p>
                    </div>
                    <div className="stat-item">
                        <p>Level 10: {data.level_10}</p>
                    </div>
                    <div className="stat-item">
                        <p>Level 9: {data.level_9}</p>
                    </div>
                    <div className="stat-item">
                        <p>Level 7-8: {data.level_7 + data.level_8}</p>
                    </div>
                    <div className="stat-item">
                        <p>Level 1-6: {data.level_1 + data.level_2 + data.level_3 + data.level_4 + data.level_5 + data.level_6}</p>
                    </div>
                </div>
                <div className="avg">
                    <div className="avgDiv">
                    <h2 className="avgH">AVG</h2>
                    </div>
                    <div className="avgDiv2">
                    <div className="avg-stat-item">
                        <img src={data.avg.rank_img} className="avg-mini-icon"/>
                    <p className="avgRank">{data.avg.rank}</p>
                    </div>
                    <div className="avg-stat-item">
                        <img src={level} className="avg-mini-icon"/>
                    <p className="avgPowerLevel">{data.avg.power_level}</p>
                    </div>
                    <div className="avg-stat-item">
                        <img src={trophyIcon} className="avg-mini-icon"/>
                    <p className="avgTrophies">{data.avg.trophies}</p>
                    </div>
                    </div>
                </div>
            </div>

        )}

        {error && (
            <div className="error">
                <img src={errorIcon} className="errorImg"/>
                <p className="errorP">Incorrect tag entered</p>
            </div>
        )}
        </div>
        
        </div>
        <footer></footer>
        
        </>
    )
}