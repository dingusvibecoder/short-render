import React from 'react';
import {Composition} from 'remotion';
import {NpcVid} from './npc/Full';
export const Root: React.FC = () => <Composition id="NpcVid" component={NpcVid} width={1080} height={1920} fps={30} durationInFrames={420} />;
