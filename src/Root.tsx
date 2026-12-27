import React from 'react';
import {Composition} from 'remotion';
import {BedVid} from './bed/Full';
export const Root: React.FC = () => <Composition id="BedVid" component={BedVid} width={1080} height={1920} fps={30} durationInFrames={420} />;
